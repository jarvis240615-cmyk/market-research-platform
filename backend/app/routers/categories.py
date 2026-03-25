from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Category, Report, ReportStatus
from app.schemas import CategoryWithChildren, CategoryResponse, ReportResponse, PaginatedResponse

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("", response_model=list[CategoryWithChildren])
def list_categories(db: Session = Depends(get_db)):
    categories = db.query(Category).filter(Category.parent_id.is_(None)).all()
    results = []
    for cat in categories:
        report_count = (
            db.query(Report)
            .filter(Report.category_id == cat.id, Report.status == ReportStatus.published)
            .count()
        )
        children_data = []
        for child in cat.children:
            child_report_count = (
                db.query(Report)
                .filter(Report.category_id == child.id, Report.status == ReportStatus.published)
                .count()
            )
            child_resp = CategoryResponse.model_validate(child)
            children_data.append(child_resp)
            report_count += child_report_count

        results.append(
            CategoryWithChildren(
                id=cat.id,
                name=cat.name,
                slug=cat.slug,
                description=cat.description,
                icon_emoji=cat.icon_emoji,
                parent_id=cat.parent_id,
                children=children_data,
                report_count=report_count,
            )
        )
    return results


@router.get("/{slug}")
def get_category_with_reports(
    slug: str,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    category = db.query(Category).filter(Category.slug == slug).first()
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    query = (
        db.query(Report)
        .filter(Report.category_id == category.id, Report.status == ReportStatus.published)
    )
    total = query.count()
    items = (
        query
        .order_by(Report.published_at.desc().nullslast(), Report.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    total_pages = (total + page_size - 1) // page_size

    return {
        "category": CategoryResponse.model_validate(category),
        "reports": PaginatedResponse(
            items=[ReportResponse.model_validate(r) for r in items],
            total=total,
            page=page,
            page_size=page_size,
            total_pages=total_pages,
        ),
    }
