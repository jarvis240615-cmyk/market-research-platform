import uuid
from datetime import datetime, timedelta, timezone

import stripe
from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models import (
    Purchase, Report, Subscription, User,
    LicenseType, SubscriptionPlan, SubscriptionStatus,
)
from app.schemas import (
    CheckoutSessionCreate, SubscriptionCreate,
    PurchaseResponse, SubscriptionResponse,
)
from app.auth import get_current_user
from app.services.storage import generate_presigned_url
from app.services.email import send_purchase_confirmation

router = APIRouter(prefix="/payments", tags=["payments"])

stripe.api_key = settings.STRIPE_SECRET_KEY

PLAN_PRICE_MAP = {
    "basic": "price_basic_placeholder",
    "professional": "price_professional_placeholder",
    "enterprise": "price_enterprise_placeholder",
}

PLAN_LIMITS = {
    "basic": 5,
    "professional": 20,
    "enterprise": 100,
}


@router.post("/checkout-session")
def create_checkout_session(
    payload: CheckoutSessionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    report = db.query(Report).filter(Report.id == payload.report_id).first()
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report not found")

    existing_purchase = (
        db.query(Purchase)
        .filter(Purchase.user_id == current_user.id, Purchase.report_id == report.id)
        .first()
    )
    if existing_purchase:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Report already purchased")

    try:
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[
                {
                    "price_data": {
                        "currency": "usd",
                        "product_data": {
                            "name": report.title,
                            "description": report.short_description or "Market Research Report",
                        },
                        "unit_amount": int(report.price * 100),
                    },
                    "quantity": 1,
                }
            ],
            mode="payment",
            success_url=f"{settings.FRONTEND_URL}/purchase/success?session_id={{CHECKOUT_SESSION_ID}}",
            cancel_url=f"{settings.FRONTEND_URL}/reports/{report.slug}",
            metadata={
                "user_id": str(current_user.id),
                "report_id": str(report.id),
                "license_type": payload.license_type,
            },
            customer_email=current_user.email,
        )
    except stripe.error.StripeError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    return {"session_id": session.id, "url": session.url}


@router.post("/subscription")
def create_subscription(
    payload: SubscriptionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if payload.plan not in PLAN_PRICE_MAP:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid plan")

    active_sub = (
        db.query(Subscription)
        .filter(
            Subscription.user_id == current_user.id,
            Subscription.status == SubscriptionStatus.active,
        )
        .first()
    )
    if active_sub:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Active subscription already exists")

    try:
        customer = stripe.Customer.create(email=current_user.email)
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[{"price": PLAN_PRICE_MAP[payload.plan], "quantity": 1}],
            mode="subscription",
            success_url=f"{settings.FRONTEND_URL}/subscription/success?session_id={{CHECKOUT_SESSION_ID}}",
            cancel_url=f"{settings.FRONTEND_URL}/pricing",
            metadata={
                "user_id": str(current_user.id),
                "plan": payload.plan,
            },
            customer=customer.id,
        )
    except stripe.error.StripeError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    return {"session_id": session.id, "url": session.url}


@router.post("/webhook")
async def stripe_webhook(request: Request, db: Session = Depends(get_db)):
    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except (ValueError, stripe.error.SignatureVerificationError):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid webhook")

    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        metadata = session.get("metadata", {})

        if session.get("mode") == "payment":
            user_id = metadata.get("user_id")
            report_id = metadata.get("report_id")
            license_type = metadata.get("license_type", "single")

            if user_id and report_id:
                report = db.query(Report).filter(Report.id == uuid.UUID(report_id)).first()
                if report:
                    purchase = Purchase(
                        user_id=uuid.UUID(user_id),
                        report_id=uuid.UUID(report_id),
                        stripe_session_id=session["id"],
                        stripe_payment_intent_id=session.get("payment_intent"),
                        amount_paid=report.price,
                        currency="usd",
                        license_type=LicenseType(license_type),
                        expires_at=datetime.now(timezone.utc) + timedelta(days=365),
                    )
                    db.add(purchase)
                    report.purchase_count += 1
                    db.commit()

                    user = db.query(User).filter(User.id == uuid.UUID(user_id)).first()
                    if user and report.full_pdf_key:
                        try:
                            download_url = generate_presigned_url(report.full_pdf_key)
                            send_purchase_confirmation(user.email, report.title, download_url)
                        except Exception:
                            pass

        elif session.get("mode") == "subscription":
            user_id = metadata.get("user_id")
            plan = metadata.get("plan", "basic")
            stripe_sub_id = session.get("subscription")
            stripe_customer_id = session.get("customer")

            if user_id:
                subscription = Subscription(
                    user_id=uuid.UUID(user_id),
                    stripe_subscription_id=stripe_sub_id,
                    stripe_customer_id=stripe_customer_id,
                    plan=SubscriptionPlan(plan),
                    status=SubscriptionStatus.active,
                    monthly_limit=PLAN_LIMITS.get(plan, 5),
                    current_period_start=datetime.now(timezone.utc),
                    current_period_end=datetime.now(timezone.utc) + timedelta(days=30),
                )
                db.add(subscription)
                db.commit()

    elif event["type"] == "customer.subscription.deleted":
        sub_data = event["data"]["object"]
        stripe_sub_id = sub_data["id"]
        subscription = (
            db.query(Subscription)
            .filter(Subscription.stripe_subscription_id == stripe_sub_id)
            .first()
        )
        if subscription:
            subscription.status = SubscriptionStatus.canceled
            db.commit()

    elif event["type"] == "invoice.payment_failed":
        sub_data = event["data"]["object"]
        stripe_sub_id = sub_data.get("subscription")
        if stripe_sub_id:
            subscription = (
                db.query(Subscription)
                .filter(Subscription.stripe_subscription_id == stripe_sub_id)
                .first()
            )
            if subscription:
                subscription.status = SubscriptionStatus.past_due
                db.commit()

    return {"status": "ok"}


@router.get("/purchases", response_model=list[PurchaseResponse])
def list_purchases(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    purchases = (
        db.query(Purchase)
        .filter(Purchase.user_id == current_user.id)
        .order_by(Purchase.created_at.desc())
        .all()
    )
    return purchases


@router.get("/download/{purchase_id}")
def download_report(
    purchase_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    purchase = (
        db.query(Purchase)
        .filter(Purchase.id == purchase_id, Purchase.user_id == current_user.id)
        .first()
    )
    if not purchase:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Purchase not found")

    if purchase.expires_at and purchase.expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Purchase expired")

    if purchase.download_count >= purchase.max_downloads:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Download limit reached")

    report = db.query(Report).filter(Report.id == purchase.report_id).first()
    if not report or not report.full_pdf_key:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report PDF not available")

    url = generate_presigned_url(report.full_pdf_key, expires_in=172800)

    purchase.download_count += 1
    purchase.download_url_generated_at = datetime.now(timezone.utc)
    db.commit()

    return {"download_url": url, "downloads_remaining": purchase.max_downloads - purchase.download_count}
