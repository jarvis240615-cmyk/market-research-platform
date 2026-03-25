import io
import json
import uuid
import traceback
from datetime import datetime, timezone

from app.celery_app import celery_app
from app.database import SessionLocal
from app.models import Report, PipelineJob, PipelineStatus, ReportStatus


def _get_db():
    db = SessionLocal()
    try:
        return db
    except Exception:
        db.close()
        raise


def _update_job(db, job_id: str, stage: str, progress: int, status: PipelineStatus = PipelineStatus.running):
    job = db.query(PipelineJob).filter(PipelineJob.id == uuid.UUID(job_id)).first()
    if job:
        job.stage = stage
        job.progress = progress
        job.status = status
        if status == PipelineStatus.running and not job.started_at:
            job.started_at = datetime.now(timezone.utc)
        if status in (PipelineStatus.completed, PipelineStatus.failed):
            job.completed_at = datetime.now(timezone.utc)
        db.commit()


def scope_report(report_id: str, db) -> dict:
    """Stage 1: Use Claude to define market scope JSON."""
    report = db.query(Report).filter(Report.id == uuid.UUID(report_id)).first()
    if not report:
        raise ValueError(f"Report {report_id} not found")

    # TODO: Replace with actual Anthropic API call to define market scope
    # For now, generate a placeholder scope based on the report title
    scope = {
        "title": report.title,
        "market_definition": f"The {report.title} market encompasses all products, services, and solutions related to this industry segment.",
        "segments": [
            {"name": "By Type", "subsegments": ["Type A", "Type B", "Type C"]},
            {"name": "By Application", "subsegments": ["Application 1", "Application 2", "Application 3"]},
            {"name": "By Region", "subsegments": ["North America", "Europe", "Asia Pacific", "Latin America", "Middle East & Africa"]},
        ],
        "key_players": [
            "Company Alpha Inc.",
            "Beta Corporation",
            "Gamma Technologies",
            "Delta Industries",
            "Epsilon Solutions",
        ],
        "base_year": 2025,
        "forecast_year": 2033,
        "currency": "USD",
    }

    report.base_year = scope["base_year"]
    report.forecast_year = scope["forecast_year"]
    db.commit()

    return scope


def gather_data(report_id: str, db, scope: dict) -> dict:
    """Stage 2: Fetch public data sources for market sizing."""
    report = db.query(Report).filter(Report.id == uuid.UUID(report_id)).first()
    if not report:
        raise ValueError(f"Report {report_id} not found")

    # TODO: Replace with actual data gathering from public APIs and databases
    # Placeholder data with realistic market values
    import random
    base_value = round(random.uniform(5.0, 150.0), 2)
    cagr = round(random.uniform(3.0, 18.0), 2)
    forecast_years = scope.get("forecast_year", 2033) - scope.get("base_year", 2025)
    forecast_value = round(base_value * ((1 + cagr / 100) ** forecast_years), 2)

    data = {
        "base_year_value_billion": base_value,
        "forecast_year_value_billion": forecast_value,
        "cagr": cagr,
        "regional_data": {
            "North America": round(base_value * 0.35, 2),
            "Europe": round(base_value * 0.25, 2),
            "Asia Pacific": round(base_value * 0.30, 2),
            "Latin America": round(base_value * 0.05, 2),
            "Middle East & Africa": round(base_value * 0.05, 2),
        },
        "drivers": [
            "Increasing demand for advanced solutions",
            "Growing adoption in emerging markets",
            "Technological advancements driving efficiency",
            "Favorable government regulations and policies",
        ],
        "restraints": [
            "High initial investment costs",
            "Lack of skilled workforce",
            "Regulatory challenges in certain regions",
        ],
    }

    report.cagr = cagr
    report.base_year_value = base_value
    report.forecast_year_value = forecast_value
    db.commit()

    return data


def write_report(report_id: str, db, scope: dict, data: dict) -> str:
    """Stage 3: Claude writes all report sections."""
    report = db.query(Report).filter(Report.id == uuid.UUID(report_id)).first()
    if not report:
        raise ValueError(f"Report {report_id} not found")

    # TODO: Replace with actual Anthropic API call to write full report content
    # Placeholder report content
    title = report.title
    base_val = data.get("base_year_value_billion", 50.0)
    forecast_val = data.get("forecast_year_value_billion", 100.0)
    cagr = data.get("cagr", 8.5)

    report_html = f"""
    <html>
    <head><title>{title}</title></head>
    <body style="font-family: Arial, sans-serif; margin: 40px; color: #333;">
        <div style="text-align: center; margin-bottom: 40px;">
            <h1 style="color: #1a1a2e; font-size: 28px;">{title}</h1>
            <p style="font-size: 16px; color: #666;">Market Research Report | {scope.get('base_year', 2025)}-{scope.get('forecast_year', 2033)}</p>
            <p style="font-size: 14px; color: #999;">Published by MarketPulse</p>
        </div>

        <h2>1. Executive Summary</h2>
        <p>The global {title.lower()} market was valued at USD {base_val} billion in {scope.get('base_year', 2025)}
           and is projected to reach USD {forecast_val} billion by {scope.get('forecast_year', 2033)},
           growing at a CAGR of {cagr}% during the forecast period.</p>
        <p>The market is driven by increasing demand across key end-use industries,
           technological advancements, and favorable regulatory frameworks in major economies.</p>

        <h2>2. Market Overview</h2>
        <h3>2.1 Market Definition</h3>
        <p>{scope.get('market_definition', 'This market encompasses all related products and services.')}</p>
        <h3>2.2 Market Dynamics</h3>
        <h4>Drivers</h4>
        <ul>
    """
    for driver in data.get("drivers", []):
        report_html += f"        <li>{driver}</li>\n"

    report_html += """
        </ul>
        <h4>Restraints</h4>
        <ul>
    """
    for restraint in data.get("restraints", []):
        report_html += f"        <li>{restraint}</li>\n"

    report_html += f"""
        </ul>

        <h2>3. Market Segmentation</h2>
    """
    for segment in scope.get("segments", []):
        report_html += f"        <h3>3.x {segment['name']}</h3>\n        <ul>\n"
        for sub in segment.get("subsegments", []):
            report_html += f"            <li>{sub}</li>\n"
        report_html += "        </ul>\n"

    report_html += f"""
        <h2>4. Regional Analysis</h2>
        <table style="width: 100%; border-collapse: collapse; margin: 20px 0;">
            <tr style="background-color: #1a1a2e; color: white;">
                <th style="padding: 10px; text-align: left;">Region</th>
                <th style="padding: 10px; text-align: right;">Market Size (USD Bn)</th>
                <th style="padding: 10px; text-align: right;">Share (%)</th>
            </tr>
    """
    regional = data.get("regional_data", {})
    for region, value in regional.items():
        share = round((value / base_val) * 100, 1) if base_val > 0 else 0
        report_html += f"""
            <tr style="border-bottom: 1px solid #ddd;">
                <td style="padding: 10px;">{region}</td>
                <td style="padding: 10px; text-align: right;">{value}</td>
                <td style="padding: 10px; text-align: right;">{share}%</td>
            </tr>
        """

    report_html += f"""
        </table>

        <h2>5. Competitive Landscape</h2>
        <p>Key players in the {title.lower()} market include:</p>
        <ul>
    """
    for player in scope.get("key_players", []):
        report_html += f"            <li>{player}</li>\n"

    report_html += """
        </ul>

        <h2>6. Conclusion & Recommendations</h2>
        <p>The market presents significant growth opportunities for established players
           and new entrants alike. Companies should focus on innovation, regional expansion,
           and strategic partnerships to capture market share during the forecast period.</p>

        <div style="margin-top: 40px; padding: 20px; background-color: #f5f5f5; border-radius: 8px;">
            <p style="font-size: 12px; color: #999;">
                Disclaimer: This report is provided for informational purposes only.
                MarketPulse makes no representations or warranties regarding the accuracy
                or completeness of the information contained herein.
            </p>
        </div>
    </body>
    </html>
    """

    report.full_description = f"Comprehensive analysis of the {title.lower()} market covering market size, share, trends, growth drivers, competitive landscape, and forecast from {scope.get('base_year', 2025)} to {scope.get('forecast_year', 2033)}."
    report.short_description = f"The global {title.lower()} market is projected to grow from USD {base_val}B to USD {forecast_val}B at a CAGR of {cagr}% ({scope.get('base_year', 2025)}-{scope.get('forecast_year', 2033)})."
    report.meta_title = f"{title} Market Size, Share & Forecast ({scope.get('base_year', 2025)}-{scope.get('forecast_year', 2033)})"
    report.meta_description = report.short_description
    report.pages = 180
    report.published_year = 2026
    report.keywords = [title.lower(), "market research", "market size", "market forecast", "industry analysis"]
    db.commit()

    return report_html


def generate_charts(report_id: str, db, data: dict) -> list:
    """Stage 4: Generate matplotlib charts as PNG bytes."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    charts = []

    # Chart 1: Market Size Bar Chart
    fig, ax = plt.subplots(figsize=(10, 6))
    base_val = data.get("base_year_value_billion", 50.0)
    forecast_val = data.get("forecast_year_value_billion", 100.0)
    cagr = data.get("cagr", 8.5)

    years = list(range(2025, 2034))
    values = []
    for i, year in enumerate(years):
        val = base_val * ((1 + cagr / 100) ** i)
        values.append(round(val, 2))

    ax.bar(years, values, color="#0066ff", alpha=0.8)
    ax.set_xlabel("Year", fontsize=12)
    ax.set_ylabel("Market Size (USD Billion)", fontsize=12)
    ax.set_title("Market Size Forecast", fontsize=14, fontweight="bold")
    ax.tick_params(axis="x", rotation=45)
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format="png", dpi=150, bbox_inches="tight")
    buf.seek(0)
    charts.append(("market_size_forecast.png", buf.getvalue()))
    plt.close(fig)

    # Chart 2: Regional Distribution Pie Chart
    fig, ax = plt.subplots(figsize=(8, 8))
    regional = data.get("regional_data", {})
    if regional:
        labels = list(regional.keys())
        sizes = list(regional.values())
        colors = ["#0066ff", "#00cc88", "#ff6b35", "#ffd166", "#8338ec"]
        explode = [0.05] * len(labels)

        ax.pie(
            sizes, explode=explode, labels=labels, colors=colors[:len(labels)],
            autopct="%1.1f%%", shadow=False, startangle=140,
            textprops={"fontsize": 11},
        )
        ax.set_title("Regional Market Distribution", fontsize=14, fontweight="bold")

    buf = io.BytesIO()
    plt.savefig(buf, format="png", dpi=150, bbox_inches="tight")
    buf.seek(0)
    charts.append(("regional_distribution.png", buf.getvalue()))
    plt.close(fig)

    # Chart 3: CAGR Growth Line Chart
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(years, values, marker="o", color="#0066ff", linewidth=2, markersize=8)
    ax.fill_between(years, values, alpha=0.1, color="#0066ff")
    ax.set_xlabel("Year", fontsize=12)
    ax.set_ylabel("Market Size (USD Billion)", fontsize=12)
    ax.set_title(f"Market Growth Trajectory (CAGR: {cagr}%)", fontsize=14, fontweight="bold")
    ax.grid(True, alpha=0.3)
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format="png", dpi=150, bbox_inches="tight")
    buf.seek(0)
    charts.append(("growth_trajectory.png", buf.getvalue()))
    plt.close(fig)

    return charts


def assemble_pdf(report_id: str, db, report_html: str, charts: list) -> bytes:
    """Stage 5: Assemble final PDF using WeasyPrint HTML->PDF."""
    import base64

    # Embed chart images into the HTML as base64
    charts_html = '<div style="page-break-before: always;"><h2>Charts & Figures</h2>'
    for chart_name, chart_bytes in charts:
        b64 = base64.b64encode(chart_bytes).decode("utf-8")
        charts_html += f"""
        <div style="text-align: center; margin: 20px 0;">
            <img src="data:image/png;base64,{b64}" style="max-width: 100%; height: auto;" />
            <p style="font-size: 12px; color: #666; margin-top: 8px;">{chart_name.replace('_', ' ').replace('.png', '').title()}</p>
        </div>
        """
    charts_html += "</div>"

    # Insert charts before closing body tag
    full_html = report_html.replace("</body>", f"{charts_html}</body>")

    try:
        from weasyprint import HTML
        pdf_bytes = HTML(string=full_html).write_pdf()
    except ImportError:
        # Fallback: if WeasyPrint is not available, generate a minimal PDF with reportlab
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas as pdf_canvas

        buf = io.BytesIO()
        c = pdf_canvas.Canvas(buf, pagesize=letter)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 720, "Market Research Report")
        c.setFont("Helvetica", 12)
        c.drawString(72, 690, f"Report ID: {report_id}")
        c.drawString(72, 670, "Generated by MarketPulse")
        c.drawString(72, 640, "Full PDF generation requires WeasyPrint.")
        c.save()
        buf.seek(0)
        pdf_bytes = buf.getvalue()

    return pdf_bytes


def quality_check(report_id: str, db, report_html: str) -> dict:
    """Stage 6: Claude reviews the report for consistency and quality."""
    # TODO: Replace with actual Anthropic API call for quality review
    # Placeholder quality check that validates basic structure
    issues = []

    if len(report_html) < 500:
        issues.append("Report content is too short")

    if "Executive Summary" not in report_html:
        issues.append("Missing Executive Summary section")

    if "Market Overview" not in report_html:
        issues.append("Missing Market Overview section")

    passed = len(issues) == 0

    return {
        "passed": passed,
        "issues": issues,
        "score": 95 if passed else 60,
        "recommendation": "approved" if passed else "needs_revision",
    }


def publish_report(report_id: str, db, pdf_bytes: bytes, charts: list) -> None:
    """Stage 7: Upload to R2 and set status to published."""
    from app.services.storage import upload_file

    report = db.query(Report).filter(Report.id == uuid.UUID(report_id)).first()
    if not report:
        raise ValueError(f"Report {report_id} not found")

    # Upload full PDF
    full_pdf_key = f"reports/{report_id}/full-report.pdf"
    upload_file(full_pdf_key, pdf_bytes, "application/pdf")
    report.full_pdf_key = full_pdf_key

    # Generate and upload a sample PDF (first few pages / truncated)
    # For now, upload the same PDF as sample (in production, you'd truncate it)
    sample_pdf_key = f"reports/{report_id}/sample-report.pdf"
    upload_file(sample_pdf_key, pdf_bytes, "application/pdf")
    report.sample_pdf_key = sample_pdf_key

    # Upload charts
    for chart_name, chart_bytes in charts:
        chart_key = f"reports/{report_id}/charts/{chart_name}"
        upload_file(chart_key, chart_bytes, "image/png")

    # Set cover image to first chart
    if charts:
        report.cover_image_key = f"reports/{report_id}/charts/{charts[0][0]}"

    report.status = ReportStatus.published
    report.published_at = datetime.now(timezone.utc)
    db.commit()


@celery_app.task(bind=True, name="app.tasks.report_pipeline.generate_report_task")
def generate_report_task(self, report_id: str, job_id: str):
    """Main orchestrator task that runs the full report generation pipeline."""
    db = _get_db()

    try:
        # Stage 1: Scoping
        _update_job(db, job_id, "scoping", 5, PipelineStatus.running)
        scope = scope_report(report_id, db)
        _update_job(db, job_id, "scoping", 15)

        # Stage 2: Data Gathering
        _update_job(db, job_id, "data_gathering", 20)
        data = gather_data(report_id, db, scope)
        _update_job(db, job_id, "data_gathering", 35)

        # Stage 3: Writing
        _update_job(db, job_id, "writing", 40)
        report_html = write_report(report_id, db, scope, data)
        _update_job(db, job_id, "writing", 60)

        # Stage 4: Charts
        _update_job(db, job_id, "charts", 65)
        charts = generate_charts(report_id, db, data)
        _update_job(db, job_id, "charts", 75)

        # Stage 5: PDF Assembly
        _update_job(db, job_id, "pdf", 80)
        pdf_bytes = assemble_pdf(report_id, db, report_html, charts)
        _update_job(db, job_id, "pdf", 85)

        # Stage 6: Quality Check
        _update_job(db, job_id, "quality_check", 88)
        qc_result = quality_check(report_id, db, report_html)
        _update_job(db, job_id, "quality_check", 92)

        if not qc_result["passed"]:
            report = db.query(Report).filter(Report.id == uuid.UUID(report_id)).first()
            if report:
                report.status = ReportStatus.failed
                db.commit()
            _update_job(db, job_id, "quality_check", 92, PipelineStatus.failed)
            job = db.query(PipelineJob).filter(PipelineJob.id == uuid.UUID(job_id)).first()
            if job:
                job.error_message = f"Quality check failed: {', '.join(qc_result['issues'])}"
                db.commit()
            return {"status": "failed", "issues": qc_result["issues"]}

        # Stage 7: Publish
        _update_job(db, job_id, "publishing", 95)
        publish_report(report_id, db, pdf_bytes, charts)
        _update_job(db, job_id, "publishing", 100, PipelineStatus.completed)

        return {"status": "completed", "report_id": report_id}

    except Exception as e:
        error_msg = f"{type(e).__name__}: {str(e)}\n{traceback.format_exc()}"
        _update_job(db, job_id, "failed", 0, PipelineStatus.failed)
        job = db.query(PipelineJob).filter(PipelineJob.id == uuid.UUID(job_id)).first()
        if job:
            job.error_message = error_msg[:2000]
            db.commit()

        report = db.query(Report).filter(Report.id == uuid.UUID(report_id)).first()
        if report:
            report.status = ReportStatus.failed
            db.commit()

        raise

    finally:
        db.close()
