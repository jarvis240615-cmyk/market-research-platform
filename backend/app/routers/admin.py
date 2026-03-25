from datetime import datetime, timezone
from decimal import Decimal
from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func
from sqlalchemy.orm import Session
from slugify import slugify

from app.database import get_db
from app.models import (
    User, Report, Purchase, PipelineJob,
    ReportStatus, PipelineStatus,
)
from app.schemas import (
    AdminDashboardResponse, RevenueStatsResponse,
    UserResponse, ReportResponse, PurchaseResponse,
    BulkGenerateRequest, PipelineJobResponse,
)
from app.auth import get_current_admin

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(get_current_admin)])


@router.get("/dashboard", response_model=AdminDashboardResponse)
def admin_dashboard(db: Session = Depends(get_db)):
    total_revenue = db.query(func.coalesce(func.sum(Purchase.amount_paid), 0)).scalar()
    total_reports = db.query(Report).count()
    published_reports = db.query(Report).filter(Report.status == ReportStatus.published).count()
    total_users = db.query(User).count()

    recent_purchases = (
        db.query(Purchase)
        .order_by(Purchase.created_at.desc())
        .limit(10)
        .all()
    )

    return AdminDashboardResponse(
        total_revenue=Decimal(str(total_revenue)),
        total_reports=total_reports,
        published_reports=published_reports,
        total_users=total_users,
        recent_purchases=[PurchaseResponse.model_validate(p) for p in recent_purchases],
    )


@router.get("/reports", response_model=list[ReportResponse])
def admin_list_reports(
    status_filter: str = Query(None, alias="status"),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    query = db.query(Report)
    if status_filter:
        query = query.filter(Report.status == status_filter)
    reports = (
        query
        .order_by(Report.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    return reports


@router.post("/reports/bulk-generate", response_model=list[PipelineJobResponse])
def bulk_generate(
    payload: BulkGenerateRequest,
    db: Session = Depends(get_db),
):
    jobs = []
    for topic in payload.topics:
        slug = slugify(topic)
        existing = db.query(Report).filter(Report.slug == slug).first()
        if existing:
            continue

        report = Report(
            title=topic,
            slug=slug,
            industry=payload.industry,
            category_id=payload.category_id,
            status=ReportStatus.generating,
        )
        db.add(report)
        db.flush()

        job = PipelineJob(
            report_id=report.id,
            status=PipelineStatus.queued,
            stage="scoping",
            progress=0,
        )
        db.add(job)
        db.flush()

        jobs.append(job)

    db.commit()

    from app.tasks.report_pipeline import generate_report_task
    for job in jobs:
        task = generate_report_task.delay(str(job.report_id), str(job.id))
        job.celery_task_id = task.id
    db.commit()

    for job in jobs:
        db.refresh(job)

    return jobs


@router.get("/users", response_model=list[UserResponse])
def admin_list_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    users = (
        db.query(User)
        .order_by(User.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    return users


@router.get("/revenue", response_model=RevenueStatsResponse)
def admin_revenue(db: Session = Depends(get_db)):
    total_revenue = db.query(func.coalesce(func.sum(Purchase.amount_paid), 0)).scalar()
    total_purchases = db.query(Purchase).count()

    now = datetime.now(timezone.utc)
    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    monthly_revenue = (
        db.query(func.coalesce(func.sum(Purchase.amount_paid), 0))
        .filter(Purchase.created_at >= month_start)
        .scalar()
    )

    avg_order = Decimal("0")
    if total_purchases > 0:
        avg_order = Decimal(str(total_revenue)) / total_purchases

    return RevenueStatsResponse(
        total_revenue=Decimal(str(total_revenue)),
        monthly_revenue=Decimal(str(monthly_revenue)),
        total_purchases=total_purchases,
        average_order_value=round(avg_order, 2),
    )
