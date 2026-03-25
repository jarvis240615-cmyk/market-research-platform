"""
HTML template to PDF builder using WeasyPrint.

Generates professional market research report PDFs with cover pages,
table of contents, branded styling, and embedded charts.
"""

import base64
from datetime import datetime


def build_report_pdf(report_data: dict) -> bytes:
    """
    Build a complete market research report PDF.

    Args:
        report_data: Dictionary containing all report sections and charts.
            Expected keys: title, year, executive_summary, market_overview,
            segmentation, regional_analysis, competitive_landscape,
            company_profiles, trends, charts.

    Returns:
        bytes: PDF file bytes.
    """
    from weasyprint import HTML

    html_content = _build_html(report_data, is_sample=False)
    pdf_bytes = HTML(string=html_content).write_pdf()
    return pdf_bytes


def build_sample_pdf(report_data: dict) -> bytes:
    """
    Build a sample version of the report PDF with watermark and truncated content.

    Includes approximately the first 20 pages worth of content with a
    "SAMPLE" watermark overlay on every page.

    Args:
        report_data: Dictionary containing all report sections and charts.

    Returns:
        bytes: PDF file bytes.
    """
    from weasyprint import HTML

    html_content = _build_html(report_data, is_sample=True)
    pdf_bytes = HTML(string=html_content).write_pdf()
    return pdf_bytes


def _build_html(report_data: dict, is_sample: bool = False) -> str:
    """
    Generate the complete HTML document for the report.

    Args:
        report_data: Report data dictionary.
        is_sample: If True, add watermark and truncate content.

    Returns:
        str: Complete HTML string ready for PDF rendering.
    """
    title = report_data.get("title", "Market Research Report")
    year = report_data.get("year", datetime.now().year)
    subtitle = f"Global Market Analysis & Forecast {year}-{year + 7}"
    charts = report_data.get("charts", {})

    # Build section list for TOC
    sections = [
        {"id": "executive-summary", "title": "Executive Summary", "number": "1"},
        {"id": "market-overview", "title": "Market Overview", "number": "2"},
        {"id": "segmentation", "title": "Market Segmentation Analysis", "number": "3"},
        {"id": "regional-analysis", "title": "Regional Analysis", "number": "4"},
        {"id": "competitive-landscape", "title": "Competitive Landscape", "number": "5"},
        {"id": "company-profiles", "title": "Company Profiles", "number": "6"},
        {"id": "trends", "title": "Market Trends & Outlook", "number": "7"},
    ]

    # Prepare chart HTML snippets
    chart_html = {}
    for chart_name, chart_bytes in charts.items():
        if chart_bytes:
            b64 = base64.b64encode(chart_bytes).decode("utf-8")
            chart_html[chart_name] = (
                f'<div class="chart-container">'
                f'<img src="data:image/png;base64,{b64}" alt="{chart_name}" />'
                f'</div>'
            )
        else:
            chart_html[chart_name] = ""

    # Prepare content sections
    def _text_to_html_paragraphs(text: str) -> str:
        """Convert plain text with double newlines into HTML paragraphs."""
        if not text:
            return ""
        paragraphs = [p.strip() for p in text.strip().split("\n\n") if p.strip()]
        result = []
        for p in paragraphs:
            # Check if the paragraph looks like a heading (short, no period at end)
            if len(p) < 80 and not p.endswith(".") and not p.endswith(":") and "\n" not in p:
                result.append(f'<h3>{p}</h3>')
            else:
                # Handle single newlines within a paragraph
                p = p.replace("\n", " ")
                result.append(f"<p>{p}</p>")
        return "\n".join(result)

    exec_summary = _text_to_html_paragraphs(report_data.get("executive_summary", ""))
    market_overview = _text_to_html_paragraphs(report_data.get("market_overview", ""))
    segmentation = _text_to_html_paragraphs(report_data.get("segmentation", ""))
    regional_analysis = _text_to_html_paragraphs(report_data.get("regional_analysis", ""))
    competitive_landscape = _text_to_html_paragraphs(report_data.get("competitive_landscape", ""))
    company_profiles = _text_to_html_paragraphs(report_data.get("company_profiles", ""))
    trends = _text_to_html_paragraphs(report_data.get("trends", ""))

    # For sample version, truncate later sections
    if is_sample:
        competitive_landscape = _truncate_html(competitive_landscape, max_paragraphs=2)
        company_profiles = (
            '<p class="sample-notice"><strong>This section is available in the full report. '
            'Purchase the complete report to access detailed company profiles, financial '
            'analysis, and strategic assessments for all major market participants.</strong></p>'
        )
        trends = (
            '<p class="sample-notice"><strong>This section is available in the full report. '
            'Purchase the complete report to access comprehensive trend analysis, technology '
            'roadmaps, and 10-year market forecasts.</strong></p>'
        )

    # Watermark CSS
    watermark_css = ""
    if is_sample:
        watermark_css = """
        .page-content::after {
            content: "SAMPLE";
            position: fixed;
            top: 40%;
            left: 50%;
            transform: translate(-50%, -50%) rotate(-35deg);
            font-size: 120pt;
            font-weight: bold;
            color: rgba(200, 50, 50, 0.08);
            z-index: 1000;
            pointer-events: none;
            letter-spacing: 20px;
        }
        """

    cover_page = _get_cover_page_html(title, year, subtitle)
    toc = _get_toc_html(sections)

    # Embed charts into appropriate sections
    market_size_chart = chart_html.get("market_size_bar_chart", "")
    segmentation_chart = chart_html.get("segmentation_pie_chart", "")
    cagr_chart = chart_html.get("cagr_comparison_chart", "")
    regional_chart = chart_html.get("regional_map_chart", "")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{title}</title>
    <style>
        /* ============================================
           BASE STYLES & PAGE SETUP
           ============================================ */
        @page {{
            size: A4;
            margin: 2.5cm 2cm 3cm 2cm;
            @top-right {{
                content: "MarketPulse Research | Confidential";
                font-size: 8pt;
                color: #7f8c9b;
                font-family: 'Helvetica Neue', Arial, sans-serif;
            }}
            @bottom-center {{
                content: counter(page);
                font-size: 9pt;
                color: #1B2A4A;
                font-family: 'Helvetica Neue', Arial, sans-serif;
            }}
            @bottom-left {{
                content: "{title}";
                font-size: 7pt;
                color: #7f8c9b;
                font-family: 'Helvetica Neue', Arial, sans-serif;
                max-width: 200px;
                text-overflow: ellipsis;
                overflow: hidden;
            }}
            @bottom-right {{
                content: "© {year} MarketPulse Research";
                font-size: 7pt;
                color: #7f8c9b;
                font-family: 'Helvetica Neue', Arial, sans-serif;
            }}
        }}

        @page :first {{
            margin: 0;
            @top-right {{ content: none; }}
            @bottom-center {{ content: none; }}
            @bottom-left {{ content: none; }}
            @bottom-right {{ content: none; }}
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Helvetica Neue', Arial, sans-serif;
            font-size: 11pt;
            line-height: 1.65;
            color: #2c3e50;
        }}

        /* ============================================
           COVER PAGE
           ============================================ */
        .cover-page {{
            page: cover;
            width: 100%;
            height: 100vh;
            background: linear-gradient(145deg, #0a1628 0%, #1B2A4A 35%, #2E5090 100%);
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            color: white;
            padding: 60px;
            page-break-after: always;
        }}

        .cover-brand {{
            font-size: 14pt;
            text-transform: uppercase;
            letter-spacing: 6px;
            color: #7AB8F5;
            margin-bottom: 60px;
            font-weight: 300;
        }}

        .cover-title {{
            font-size: 32pt;
            font-weight: 700;
            line-height: 1.2;
            margin-bottom: 20px;
            max-width: 80%;
            color: #ffffff;
        }}

        .cover-subtitle {{
            font-size: 16pt;
            font-weight: 300;
            color: #A8D4FF;
            margin-bottom: 50px;
            letter-spacing: 1px;
        }}

        .cover-divider {{
            width: 80px;
            height: 3px;
            background: #F39C12;
            margin: 30px auto;
        }}

        .cover-meta {{
            font-size: 11pt;
            color: #85929E;
            margin-top: 30px;
            line-height: 1.8;
        }}

        .cover-badge {{
            display: inline-block;
            border: 1px solid #4A90D9;
            padding: 8px 24px;
            border-radius: 4px;
            font-size: 10pt;
            color: #7AB8F5;
            text-transform: uppercase;
            letter-spacing: 2px;
            margin-top: 40px;
        }}

        /* ============================================
           TABLE OF CONTENTS
           ============================================ */
        .toc-page {{
            page-break-after: always;
        }}

        .toc-title {{
            font-size: 22pt;
            font-weight: 700;
            color: #1B2A4A;
            margin-bottom: 8px;
        }}

        .toc-underline {{
            width: 60px;
            height: 3px;
            background: #F39C12;
            margin-bottom: 35px;
        }}

        .toc-entry {{
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            padding: 10px 0;
            border-bottom: 1px dotted #d5dbe0;
            font-size: 11.5pt;
        }}

        .toc-entry-number {{
            color: #2E5090;
            font-weight: 700;
            margin-right: 12px;
            min-width: 24px;
        }}

        .toc-entry-title {{
            flex: 1;
            color: #2c3e50;
        }}

        .toc-entry-title a {{
            color: #2c3e50;
            text-decoration: none;
        }}

        .toc-entry-title a:hover {{
            color: #2E5090;
        }}

        /* ============================================
           CONTENT SECTIONS
           ============================================ */
        .page-content {{
            position: relative;
        }}

        .section {{
            page-break-before: always;
            padding-top: 10px;
        }}

        .section:first-of-type {{
            page-break-before: auto;
        }}

        .section-number {{
            font-size: 13pt;
            font-weight: 700;
            color: #2E5090;
            text-transform: uppercase;
            letter-spacing: 3px;
            margin-bottom: 4px;
        }}

        .section-title {{
            font-size: 22pt;
            font-weight: 700;
            color: #1B2A4A;
            margin-bottom: 6px;
            line-height: 1.3;
        }}

        .section-underline {{
            width: 50px;
            height: 3px;
            background: #F39C12;
            margin-bottom: 28px;
        }}

        h3 {{
            font-size: 13pt;
            font-weight: 700;
            color: #1B2A4A;
            margin-top: 24px;
            margin-bottom: 10px;
            padding-bottom: 4px;
            border-bottom: 1px solid #e8ecf0;
        }}

        p {{
            margin-bottom: 14px;
            text-align: justify;
            hyphens: auto;
        }}

        /* ============================================
           CHARTS
           ============================================ */
        .chart-container {{
            text-align: center;
            margin: 28px 0;
            page-break-inside: avoid;
        }}

        .chart-container img {{
            max-width: 100%;
            height: auto;
            border: 1px solid #e8ecf0;
            border-radius: 4px;
            box-shadow: 0 1px 4px rgba(0, 0, 0, 0.06);
        }}

        /* ============================================
           SAMPLE NOTICE
           ============================================ */
        .sample-notice {{
            background: #fff8e1;
            border-left: 4px solid #F39C12;
            padding: 16px 20px;
            margin: 24px 0;
            font-size: 10.5pt;
            color: #5d4e37;
            border-radius: 0 4px 4px 0;
        }}

        /* ============================================
           DISCLAIMER / FOOTER
           ============================================ */
        .disclaimer {{
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #d5dbe0;
            font-size: 8pt;
            color: #7f8c9b;
            line-height: 1.5;
        }}

        /* ============================================
           WATERMARK (sample reports)
           ============================================ */
        {watermark_css}
    </style>
</head>
<body>

    {cover_page}

    {toc}

    <div class="page-content">

        <!-- Section 1: Executive Summary -->
        <div class="section" id="executive-summary">
            <div class="section-number">Section 01</div>
            <div class="section-title">Executive Summary</div>
            <div class="section-underline"></div>
            {exec_summary}
        </div>

        <!-- Section 2: Market Overview -->
        <div class="section" id="market-overview">
            <div class="section-number">Section 02</div>
            <div class="section-title">Market Overview</div>
            <div class="section-underline"></div>
            {market_overview}
            {market_size_chart}
        </div>

        <!-- Section 3: Market Segmentation -->
        <div class="section" id="segmentation">
            <div class="section-number">Section 03</div>
            <div class="section-title">Market Segmentation Analysis</div>
            <div class="section-underline"></div>
            {segmentation}
            {segmentation_chart}
        </div>

        <!-- Section 4: Regional Analysis -->
        <div class="section" id="regional-analysis">
            <div class="section-number">Section 04</div>
            <div class="section-title">Regional Analysis</div>
            <div class="section-underline"></div>
            {regional_analysis}
            {regional_chart}
        </div>

        <!-- Section 5: Competitive Landscape -->
        <div class="section" id="competitive-landscape">
            <div class="section-number">Section 05</div>
            <div class="section-title">Competitive Landscape</div>
            <div class="section-underline"></div>
            {competitive_landscape}
            {cagr_chart}
        </div>

        <!-- Section 6: Company Profiles -->
        <div class="section" id="company-profiles">
            <div class="section-number">Section 06</div>
            <div class="section-title">Company Profiles</div>
            <div class="section-underline"></div>
            {company_profiles}
        </div>

        <!-- Section 7: Trends & Outlook -->
        <div class="section" id="trends">
            <div class="section-number">Section 07</div>
            <div class="section-title">Market Trends & Outlook</div>
            <div class="section-underline"></div>
            {trends}
        </div>

        <!-- Disclaimer -->
        <div class="disclaimer">
            <p><strong>Disclaimer:</strong> This report is published by MarketPulse Research for
            informational purposes only. The information contained herein has been obtained from
            sources believed to be reliable, but no guarantee is made as to its accuracy or
            completeness. This report does not constitute investment advice, and MarketPulse
            Research accepts no liability for any loss arising from reliance on the information
            presented. Reproduction or redistribution of this report without prior written
            consent is strictly prohibited.</p>
            <p>Published: {datetime.now().strftime("%B %Y")} | Report ID: MPR-{year}-{abs(hash(title)) % 100000:05d}</p>
        </div>

    </div>

</body>
</html>"""

    return html


def _get_cover_page_html(title: str, year: int, subtitle: str) -> str:
    """
    Generate HTML for the professional cover page.

    Args:
        title: Report title.
        year: Report year.
        subtitle: Report subtitle.

    Returns:
        str: Cover page HTML.
    """
    published_date = datetime.now().strftime("%B %Y")

    return f"""
    <div class="cover-page">
        <div class="cover-brand">MarketPulse Research</div>
        <div class="cover-divider"></div>
        <div class="cover-title">{title}</div>
        <div class="cover-subtitle">{subtitle}</div>
        <div class="cover-divider"></div>
        <div class="cover-meta">
            Published: {published_date}<br>
            Report Period: {year} - {year + 7}<br>
            Pages: 120+ | Charts: 45+ | Tables: 30+
        </div>
        <div class="cover-badge">Comprehensive Market Intelligence</div>
    </div>
    """


def _get_toc_html(sections: list) -> str:
    """
    Generate HTML for the table of contents.

    Args:
        sections: List of dicts with 'id', 'title', and 'number' keys.

    Returns:
        str: Table of contents HTML.
    """
    entries = ""
    for section in sections:
        entries += f"""
        <div class="toc-entry">
            <span class="toc-entry-number">{section['number']}</span>
            <span class="toc-entry-title">
                <a href="#{section['id']}">{section['title']}</a>
            </span>
        </div>
        """

    return f"""
    <div class="toc-page">
        <div class="toc-title">Table of Contents</div>
        <div class="toc-underline"></div>
        {entries}
    </div>
    """


def _truncate_html(html_content: str, max_paragraphs: int = 3) -> str:
    """
    Truncate HTML content to a specified number of paragraphs.

    Args:
        html_content: HTML string containing <p> and <h3> tags.
        max_paragraphs: Maximum number of paragraphs to keep.

    Returns:
        str: Truncated HTML with a continuation notice.
    """
    if not html_content:
        return ""

    parts = html_content.split("</p>")
    if len(parts) <= max_paragraphs:
        return html_content

    truncated = "</p>".join(parts[:max_paragraphs]) + "</p>"
    truncated += (
        '\n<p class="sample-notice"><strong>Content truncated in sample version. '
        "Purchase the full report for complete analysis including detailed data tables, "
        "additional charts, and comprehensive commentary.</strong></p>"
    )
    return truncated
