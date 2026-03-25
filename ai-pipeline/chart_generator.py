"""
Matplotlib chart generators for market research reports.

Each function produces publication-quality PNG chart bytes using a professional
color scheme and styling suitable for embedding in PDF reports.
"""

import io
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for server-side rendering
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np


# Professional color palette (navy/blue brand scheme)
COLORS = [
    "#1B2A4A",  # Deep navy
    "#2E5090",  # Royal blue
    "#4A90D9",  # Medium blue
    "#7AB8F5",  # Light blue
    "#A8D4FF",  # Pale blue
    "#34495E",  # Dark slate
    "#5D6D7E",  # Medium slate
    "#85929E",  # Light slate
    "#F39C12",  # Accent gold
    "#E74C3C",  # Accent red
]

BACKGROUND_COLOR = "#FAFBFC"
GRID_COLOR = "#E0E4E8"
TEXT_COLOR = "#1B2A4A"
FONT_FAMILY = "sans-serif"


def _apply_style(fig, ax):
    """Apply consistent professional styling to a chart."""
    fig.patch.set_facecolor(BACKGROUND_COLOR)
    ax.set_facecolor(BACKGROUND_COLOR)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(GRID_COLOR)
    ax.spines["bottom"].set_color(GRID_COLOR)
    ax.tick_params(colors=TEXT_COLOR, labelsize=10)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
    ax.grid(axis="y", color=GRID_COLOR, linestyle="-", linewidth=0.7, alpha=0.8)
    ax.set_axisbelow(True)


def _fig_to_png_bytes(fig) -> bytes:
    """Render a matplotlib figure to PNG bytes and close it."""
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    buf.seek(0)
    return buf.read()


def market_size_bar_chart(years: list, values: list, title: str) -> bytes:
    """
    Generate a bar chart showing market size over time.

    Args:
        years: List of years (e.g., [2025, 2026, 2027, ...]).
        values: List of market size values in USD billions.
        title: Chart title string.

    Returns:
        bytes: PNG image bytes.
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    _apply_style(fig, ax)

    x = np.arange(len(years))
    bar_width = 0.6

    # Create gradient effect using color interpolation
    n = len(years)
    bar_colors = []
    for i in range(n):
        ratio = i / max(n - 1, 1)
        # Interpolate between deep navy and medium blue
        r = int(27 + ratio * (74 - 27))
        g = int(42 + ratio * (144 - 42))
        b = int(74 + ratio * (217 - 74))
        bar_colors.append(f"#{r:02x}{g:02x}{b:02x}")

    bars = ax.bar(x, values, width=bar_width, color=bar_colors, edgecolor="white", linewidth=0.5)

    # Add value labels on top of each bar
    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + max(values) * 0.02,
            f"${val:,.1f}B",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
            color=TEXT_COLOR,
        )

    ax.set_xticks(x)
    ax.set_xticklabels([str(y) for y in years], fontsize=10)
    ax.set_ylabel("Market Size (USD Billion)", fontsize=11, color=TEXT_COLOR, fontweight="medium")
    ax.set_title(title, fontsize=14, fontweight="bold", color=TEXT_COLOR, pad=20)
    ax.set_ylim(0, max(values) * 1.18)

    # Remove y-axis gridline at zero
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}B"))

    fig.tight_layout()
    return _fig_to_png_bytes(fig)


def segmentation_pie_chart(labels: list, values: list, title: str) -> bytes:
    """
    Generate a pie/donut chart showing market segmentation.

    Args:
        labels: List of segment names.
        values: List of segment values or percentages.
        title: Chart title string.

    Returns:
        bytes: PNG image bytes.
    """
    fig, ax = plt.subplots(figsize=(10, 7))
    fig.patch.set_facecolor(BACKGROUND_COLOR)

    n = len(labels)
    colors = COLORS[:n] if n <= len(COLORS) else (COLORS * ((n // len(COLORS)) + 1))[:n]

    # Create donut chart
    wedges, texts, autotexts = ax.pie(
        values,
        labels=None,
        autopct=lambda pct: f"{pct:.1f}%" if pct > 3 else "",
        startangle=90,
        colors=colors,
        pctdistance=0.78,
        wedgeprops=dict(width=0.45, edgecolor="white", linewidth=2),
    )

    for autotext in autotexts:
        autotext.set_fontsize(10)
        autotext.set_fontweight("bold")
        autotext.set_color("white")

    # Add center text
    ax.text(0, 0, "Market\nShare", ha="center", va="center", fontsize=13,
            fontweight="bold", color=TEXT_COLOR)

    # Add legend
    legend = ax.legend(
        wedges,
        [f"{label} ({val:,.1f}%)" if sum(values) <= 200 else f"{label} (${val:,.1f}B)"
         for label, val in zip(labels, values)],
        title="Segments",
        loc="center left",
        bbox_to_anchor=(1.0, 0.5),
        fontsize=10,
        title_fontsize=11,
        frameon=True,
        fancybox=True,
        shadow=False,
        edgecolor=GRID_COLOR,
    )
    legend.get_title().set_fontweight("bold")
    legend.get_title().set_color(TEXT_COLOR)

    ax.set_title(title, fontsize=14, fontweight="bold", color=TEXT_COLOR, pad=20)

    fig.tight_layout()
    return _fig_to_png_bytes(fig)


def cagr_comparison_chart(companies: list, cagr_values: list) -> bytes:
    """
    Generate a horizontal bar chart comparing CAGR across companies.

    Args:
        companies: List of company names.
        cagr_values: List of CAGR percentages.

    Returns:
        bytes: PNG image bytes.
    """
    fig, ax = plt.subplots(figsize=(10, max(6, len(companies) * 0.7 + 1)))
    _apply_style(fig, ax)

    # Sort by CAGR value for better visual presentation
    sorted_pairs = sorted(zip(companies, cagr_values), key=lambda x: x[1])
    sorted_companies, sorted_values = zip(*sorted_pairs) if sorted_pairs else ([], [])

    y = np.arange(len(sorted_companies))
    bar_height = 0.55

    # Color bars based on value intensity
    max_val = max(sorted_values) if sorted_values else 1
    bar_colors = []
    for v in sorted_values:
        ratio = v / max_val
        r = int(27 + (1 - ratio) * (122 - 27))
        g = int(42 + (1 - ratio) * (184 - 42))
        b = int(74 + (1 - ratio) * (245 - 74))
        bar_colors.append(f"#{r:02x}{g:02x}{b:02x}")

    bars = ax.barh(y, sorted_values, height=bar_height, color=bar_colors,
                   edgecolor="white", linewidth=0.5)

    # Add value labels at the end of each bar
    for bar, val in zip(bars, sorted_values):
        ax.text(
            bar.get_width() + max_val * 0.02,
            bar.get_y() + bar.get_height() / 2,
            f"{val:.1f}%",
            ha="left",
            va="center",
            fontsize=10,
            fontweight="bold",
            color=TEXT_COLOR,
        )

    ax.set_yticks(y)
    ax.set_yticklabels(sorted_companies, fontsize=10)
    ax.set_xlabel("CAGR (%)", fontsize=11, color=TEXT_COLOR, fontweight="medium")
    ax.set_title("Compound Annual Growth Rate Comparison", fontsize=14,
                 fontweight="bold", color=TEXT_COLOR, pad=20)
    ax.set_xlim(0, max_val * 1.2)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.0f}%"))

    # Adjust grid to x-axis for horizontal bar chart
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", color=GRID_COLOR, linestyle="-", linewidth=0.7, alpha=0.8)

    fig.tight_layout()
    return _fig_to_png_bytes(fig)


def regional_map_chart(regions: list, values: list) -> bytes:
    """
    Generate a horizontal bar chart showing regional market distribution.

    Uses horizontal bar chart as a practical fallback for geographic visualization.

    Args:
        regions: List of region names.
        values: List of market share values or percentages.

    Returns:
        bytes: PNG image bytes.
    """
    fig, ax = plt.subplots(figsize=(10, max(5, len(regions) * 0.9 + 1)))
    _apply_style(fig, ax)

    # Sort regions by value for visual clarity
    sorted_pairs = sorted(zip(regions, values), key=lambda x: x[1], reverse=True)
    sorted_regions, sorted_values = zip(*sorted_pairs) if sorted_pairs else ([], [])

    y = np.arange(len(sorted_regions))
    bar_height = 0.55

    # Assign distinct colors from the palette
    n = len(sorted_regions)
    bar_colors = COLORS[:n] if n <= len(COLORS) else (COLORS * ((n // len(COLORS)) + 1))[:n]

    bars = ax.barh(y, sorted_values, height=bar_height, color=bar_colors,
                   edgecolor="white", linewidth=0.5)

    # Add value labels and percentage of total
    total = sum(sorted_values) if sorted_values else 1
    for bar, val in zip(bars, sorted_values):
        pct = val / total * 100
        label_text = f"${val:,.1f}B ({pct:.1f}%)" if val >= 1 else f"${val:,.2f}B ({pct:.1f}%)"
        ax.text(
            bar.get_width() + max(sorted_values) * 0.02,
            bar.get_y() + bar.get_height() / 2,
            label_text,
            ha="left",
            va="center",
            fontsize=10,
            fontweight="bold",
            color=TEXT_COLOR,
        )

    ax.set_yticks(y)
    ax.set_yticklabels(sorted_regions, fontsize=11, fontweight="medium")
    ax.set_xlabel("Market Size (USD Billion)", fontsize=11, color=TEXT_COLOR, fontweight="medium")
    ax.set_title("Regional Market Distribution", fontsize=14,
                 fontweight="bold", color=TEXT_COLOR, pad=20)
    ax.set_xlim(0, max(sorted_values) * 1.35 if sorted_values else 1)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}B"))

    # Adjust grid
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", color=GRID_COLOR, linestyle="-", linewidth=0.7, alpha=0.8)

    fig.tight_layout()
    return _fig_to_png_bytes(fig)
