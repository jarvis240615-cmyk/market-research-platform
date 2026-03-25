from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.responses import Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Report, BlogPost, Category, ReportStatus
from app.schemas import BlogPostResponse, PaginatedResponse
from app.config import settings

router = APIRouter(prefix="/seo", tags=["seo"])


@router.get("/sitemap.xml", response_class=Response)
def sitemap(db: Session = Depends(get_db)):
    base_url = settings.FRONTEND_URL

    urls = []

    urls.append(f"  <url><loc>{base_url}/</loc><priority>1.0</priority></url>")
    urls.append(f"  <url><loc>{base_url}/reports</loc><priority>0.9</priority></url>")
    urls.append(f"  <url><loc>{base_url}/categories</loc><priority>0.8</priority></url>")
    urls.append(f"  <url><loc>{base_url}/pricing</loc><priority>0.7</priority></url>")
    urls.append(f"  <url><loc>{base_url}/blog</loc><priority>0.7</priority></url>")

    categories = db.query(Category).all()
    for cat in categories:
        urls.append(
            f"  <url><loc>{base_url}/categories/{cat.slug}</loc><priority>0.7</priority></url>"
        )

    reports = db.query(Report).filter(Report.status == ReportStatus.published).all()
    for report in reports:
        lastmod = ""
        if report.published_at:
            lastmod = f"<lastmod>{report.published_at.strftime('%Y-%m-%d')}</lastmod>"
        urls.append(
            f"  <url><loc>{base_url}/reports/{report.slug}</loc>{lastmod}<priority>0.8</priority></url>"
        )

    blog_posts = db.query(BlogPost).filter(BlogPost.published == True).all()
    for post in blog_posts:
        lastmod = ""
        if post.published_at:
            lastmod = f"<lastmod>{post.published_at.strftime('%Y-%m-%d')}</lastmod>"
        urls.append(
            f"  <url><loc>{base_url}/blog/{post.slug}</loc>{lastmod}<priority>0.6</priority></url>"
        )

    xml_content = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml_content += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml_content += "\n".join(urls)
    xml_content += "\n</urlset>"

    return Response(content=xml_content, media_type="application/xml")


@router.get("/robots.txt", response_class=Response)
def robots_txt():
    base_url = settings.FRONTEND_URL
    content = f"""User-agent: *
Allow: /
Disallow: /admin/
Disallow: /auth/
Disallow: /payments/

Sitemap: {base_url}/seo/sitemap.xml
"""
    return Response(content=content, media_type="text/plain")


@router.get("/blog", response_model=PaginatedResponse)
def list_blog_posts(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    query = db.query(BlogPost).filter(BlogPost.published == True)
    total = query.count()
    items = (
        query
        .order_by(BlogPost.published_at.desc().nullslast(), BlogPost.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    total_pages = (total + page_size - 1) // page_size
    return PaginatedResponse(
        items=[BlogPostResponse.model_validate(p) for p in items],
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@router.get("/blog/{slug}", response_model=BlogPostResponse)
def get_blog_post(slug: str, db: Session = Depends(get_db)):
    post = db.query(BlogPost).filter(BlogPost.slug == slug, BlogPost.published == True).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog post not found")
    post.view_count += 1
    db.commit()
    db.refresh(post)
    return post
