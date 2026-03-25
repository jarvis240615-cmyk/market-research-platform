import json
import uuid
from datetime import datetime, timezone

from app.celery_app import celery_app
from app.database import SessionLocal
from app.models import Report, BlogPost, ReportStatus
from app.config import settings


def _get_db():
    db = SessionLocal()
    try:
        return db
    except Exception:
        db.close()
        raise


@celery_app.task(name="app.tasks.seo_tasks.submit_url_to_gsc")
def submit_url_to_gsc(url: str):
    """Submit a URL to Google Search Console for indexing."""
    try:
        import httpx

        # Build the request to Google Indexing API
        # In production, you'd use proper OAuth2 with service account credentials
        endpoint = "https://indexing.googleapis.com/v3/urlNotifications:publish"

        # TODO: Implement proper Google service account authentication
        # For now, this is a placeholder that logs the intent
        payload = {
            "url": url,
            "type": "URL_UPDATED",
        }

        print(f"[GSC] Would submit URL for indexing: {url}")
        print(f"[GSC] Payload: {json.dumps(payload)}")

        # Actual implementation would be:
        # from google.oauth2 import service_account
        # credentials = service_account.Credentials.from_service_account_info({
        #     "client_email": settings.GOOGLE_CLIENT_EMAIL,
        #     "private_key": settings.GOOGLE_PRIVATE_KEY,
        #     "token_uri": "https://oauth2.googleapis.com/token",
        # }, scopes=["https://www.googleapis.com/auth/indexing"])
        #
        # from google.auth.transport.requests import Request
        # credentials.refresh(Request())
        #
        # response = httpx.post(
        #     endpoint,
        #     json=payload,
        #     headers={"Authorization": f"Bearer {credentials.token}"},
        # )
        # return response.json()

        return {"status": "submitted", "url": url}

    except Exception as e:
        print(f"[GSC] Failed to submit URL: {e}")
        return {"status": "failed", "url": url, "error": str(e)}


@celery_app.task(name="app.tasks.seo_tasks.generate_blog_post")
def generate_blog_post(report_id: str):
    """Generate an SEO blog post from a published report."""
    db = _get_db()

    try:
        report = db.query(Report).filter(Report.id == uuid.UUID(report_id)).first()
        if not report:
            return {"status": "failed", "error": "Report not found"}

        # TODO: Replace with actual Anthropic/OpenAI API call for blog content
        # Placeholder blog post content
        title = f"{report.title}: Market Insights & Growth Analysis"
        slug = f"{report.slug}-market-insights"

        existing = db.query(BlogPost).filter(BlogPost.slug == slug).first()
        if existing:
            return {"status": "skipped", "reason": "Blog post already exists"}

        cagr_text = f"{report.cagr}%" if report.cagr else "significant"
        base_val = f"USD {report.base_year_value} billion" if report.base_year_value else "a substantial figure"
        forecast_val = f"USD {report.forecast_year_value} billion" if report.forecast_year_value else "significant growth"

        content = f"""
<article>
<h1>{title}</h1>

<p>The global {report.title.lower()} market is experiencing remarkable growth, driven by
technological advancement and increasing demand across key industries. According to our latest
market research report, the market is expected to grow at a CAGR of {cagr_text} during the
forecast period of {report.base_year or 2025}-{report.forecast_year or 2033}.</p>

<h2>Market Size & Forecast</h2>
<p>The {report.title.lower()} market was valued at {base_val} in {report.base_year or 2025}
and is projected to reach {forecast_val} by {report.forecast_year or 2033}. This growth is
fueled by increasing adoption in emerging economies and technological innovation.</p>

<h2>Key Market Drivers</h2>
<ul>
<li>Rising demand for advanced solutions across multiple industries</li>
<li>Growing investment in research and development</li>
<li>Supportive government policies and regulations</li>
<li>Increasing adoption of digital technologies</li>
<li>Expanding applications in emerging markets</li>
</ul>

<h2>Regional Analysis</h2>
<p>North America currently dominates the {report.title.lower()} market, accounting for the
largest share of global revenue. However, the Asia Pacific region is expected to witness the
fastest growth during the forecast period, driven by rapid industrialization and increasing
investment in technology infrastructure.</p>

<h2>Competitive Landscape</h2>
<p>The market is characterized by the presence of several key players who are actively investing
in product development, strategic partnerships, and geographic expansion to strengthen their
market position.</p>

<h2>Conclusion</h2>
<p>The {report.title.lower()} market presents lucrative opportunities for stakeholders across
the value chain. For a comprehensive analysis including detailed market sizing, segmentation,
competitive analysis, and strategic recommendations, access our full report.</p>
</article>
"""

        blog_post = BlogPost(
            title=title,
            slug=slug,
            content=content.strip(),
            report_id=report.id,
            meta_title=f"{report.title} Market Size, Share & Growth ({report.base_year or 2025}-{report.forecast_year or 2033})",
            meta_description=f"Explore the {report.title.lower()} market analysis with market size, share, trends, growth drivers and forecast from {report.base_year or 2025} to {report.forecast_year or 2033}.",
            published=True,
            published_at=datetime.now(timezone.utc),
        )
        db.add(blog_post)
        db.commit()

        # Submit the blog post URL to Google Search Console
        blog_url = f"{settings.FRONTEND_URL}/blog/{slug}"
        submit_url_to_gsc.delay(blog_url)

        return {"status": "completed", "blog_post_slug": slug}

    except Exception as e:
        print(f"[BlogGen] Failed to generate blog post: {e}")
        return {"status": "failed", "error": str(e)}

    finally:
        db.close()


@celery_app.task(name="app.tasks.seo_tasks.update_sitemap")
def update_sitemap():
    """Regenerate and submit sitemap to search engines."""
    db = _get_db()

    try:
        base_url = settings.FRONTEND_URL

        urls = []
        urls.append({"loc": f"{base_url}/", "priority": "1.0"})
        urls.append({"loc": f"{base_url}/reports", "priority": "0.9"})
        urls.append({"loc": f"{base_url}/categories", "priority": "0.8"})
        urls.append({"loc": f"{base_url}/pricing", "priority": "0.7"})
        urls.append({"loc": f"{base_url}/blog", "priority": "0.7"})

        reports = db.query(Report).filter(Report.status == ReportStatus.published).all()
        for report in reports:
            urls.append({
                "loc": f"{base_url}/reports/{report.slug}",
                "priority": "0.8",
                "lastmod": report.published_at.strftime("%Y-%m-%d") if report.published_at else None,
            })

        blog_posts = db.query(BlogPost).filter(BlogPost.published == True).all()
        for post in blog_posts:
            urls.append({
                "loc": f"{base_url}/blog/{post.slug}",
                "priority": "0.6",
                "lastmod": post.published_at.strftime("%Y-%m-%d") if post.published_at else None,
            })

        # Build sitemap XML
        xml_parts = ['<?xml version="1.0" encoding="UTF-8"?>']
        xml_parts.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')

        for url_entry in urls:
            xml_parts.append("  <url>")
            xml_parts.append(f"    <loc>{url_entry['loc']}</loc>")
            if url_entry.get("lastmod"):
                xml_parts.append(f"    <lastmod>{url_entry['lastmod']}</lastmod>")
            xml_parts.append(f"    <priority>{url_entry['priority']}</priority>")
            xml_parts.append("  </url>")

        xml_parts.append("</urlset>")
        sitemap_xml = "\n".join(xml_parts)

        # Upload sitemap to R2 for static serving
        from app.services.storage import upload_file
        upload_file("sitemap.xml", sitemap_xml.encode("utf-8"), "application/xml")

        # Ping search engines
        import httpx
        ping_urls = [
            f"https://www.google.com/ping?sitemap={base_url}/seo/sitemap.xml",
        ]
        for ping_url in ping_urls:
            try:
                with httpx.Client(timeout=10) as client:
                    client.get(ping_url)
                print(f"[Sitemap] Pinged: {ping_url}")
            except Exception as e:
                print(f"[Sitemap] Failed to ping {ping_url}: {e}")

        return {"status": "completed", "url_count": len(urls)}

    except Exception as e:
        print(f"[Sitemap] Failed to update sitemap: {e}")
        return {"status": "failed", "error": str(e)}

    finally:
        db.close()
