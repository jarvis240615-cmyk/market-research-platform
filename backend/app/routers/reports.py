import uuid
from decimal import Decimal
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.responses import RedirectResponse
from sqlalchemy import or_
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models import Report, ReportStatus, Category
from app.schemas import (
    ReportCreate, ReportUpdate, ReportResponse, ReportDetailResponse,
    PaginatedResponse,
)
from app.auth import get_current_admin
from app.services.storage import generate_presigned_url

router = APIRouter(prefix="/reports", tags=["reports"])


def _build_report_query(db: Session, category_slug: Optional[str], industry: Optional[str],
                        price_min: Optional[Decimal], price_max: Optional[Decimal],
                        search: Optional[str]):
    query = db.query(Report).filter(Report.status == ReportStatus.published)

    if category_slug:
        cat = db.query(Category).filter(Category.slug == category_slug).first()
        if cat:
            query = query.filter(Report.category_id == cat.id)

    if industry:
        query = query.filter(Report.industry.ilike(f"%{industry}%"))

    if price_min is not None:
        query = query.filter(Report.price >= price_min)

    if price_max is not None:
        query = query.filter(Report.price <= price_max)

    if search:
        search_term = f"%{search}%"
        query = query.filter(
            or_(
                Report.title.ilike(search_term),
                Report.short_description.ilike(search_term),
                Report.industry.ilike(search_term),
            )
        )

    return query


@router.get("", response_model=PaginatedResponse)
def list_reports(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    category: Optional[str] = Query(None),
    industry: Optional[str] = Query(None),
    price_min: Optional[Decimal] = Query(None),
    price_max: Optional[Decimal] = Query(None),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    query = _build_report_query(db, category, industry, price_min, price_max, search)
    total = query.count()
    items = (
        query
        .order_by(Report.published_at.desc().nullslast(), Report.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    total_pages = (total + page_size - 1) // page_size
    return PaginatedResponse(
        items=[ReportResponse.model_validate(r) for r in items],
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@router.get("/featured", response_model=list[ReportResponse])
def featured_reports(db: Session = Depends(get_db)):
    reports = (
        db.query(Report)
        .filter(Report.status == ReportStatus.published)
        .order_by(Report.purchase_count.desc())
        .limit(12)
        .all()
    )
    return reports


@router.get("/recent", response_model=list[ReportResponse])
def recent_reports(db: Session = Depends(get_db)):
    reports = (
        db.query(Report)
        .filter(Report.status == ReportStatus.published)
        .order_by(Report.published_at.desc().nullslast(), Report.created_at.desc())
        .limit(20)
        .all()
    )
    return reports


@router.get("/{slug}", response_model=ReportDetailResponse)
def get_report(slug: str, db: Session = Depends(get_db)):
    report = (
        db.query(Report)
        .options(joinedload(Report.category))
        .filter(Report.slug == slug)
        .first()
    )
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report not found")
    report.view_count += 1
    db.commit()
    db.refresh(report)
    return report


@router.get("/{slug}/sample")
def get_sample_pdf(slug: str, db: Session = Depends(get_db)):
    report = db.query(Report).filter(Report.slug == slug).first()
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report not found")
    if not report.sample_pdf_key:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sample PDF not available")
    url = generate_presigned_url(report.sample_pdf_key, expires_in=3600)
    return RedirectResponse(url=url, status_code=302)


@router.post("", response_model=ReportDetailResponse, status_code=status.HTTP_201_CREATED)
def create_report(
    payload: ReportCreate,
    admin=Depends(get_current_admin),
    db: Session = Depends(get_db),
):
    existing = db.query(Report).filter(Report.slug == payload.slug).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Report with this slug already exists")
    report = Report(**payload.model_dump())
    db.add(report)
    db.commit()
    db.refresh(report)
    return report


@router.put("/{id}", response_model=ReportDetailResponse)
def update_report(
    id: uuid.UUID,
    payload: ReportUpdate,
    admin=Depends(get_current_admin),
    db: Session = Depends(get_db),
):
    report = db.query(Report).filter(Report.id == id).first()
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report not found")
    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(report, field, value)
    db.commit()
    db.refresh(report)
    return report


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_report(
    id: uuid.UUID,
    admin=Depends(get_current_admin),
    db: Session = Depends(get_db),
):
    report = db.query(Report).filter(Report.id == id).first()
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report not found")
    db.delete(report)
    db.commit()
    return None
