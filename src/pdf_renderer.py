"""
Mobile-First PDF Renderer for Placement Street Briefing.

Generates a phone-sized portrait PDF (430 x 680 pt) with generous readable typography,
clickable article headlines, color-coded bank tags, market snapshot grid, and page numbers
so the digest opens effortlessly at 100% width on Android & iOS without pinch-zooming.
"""

from __future__ import annotations

import io
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING
from xml.sax.saxutils import escape as xml_escape

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

if TYPE_CHECKING:
    from digest import Article, MarketQuote

# Phone-friendly portrait dimensions (fits 100% phone screen width with zero pinch-zoom)
MOBILE_PAGE_SIZE = (430, 680)
MARGIN_X = 20
MARGIN_TOP = 22
MARGIN_BOTTOM = 28
CONTENT_WIDTH = MOBILE_PAGE_SIZE[0] - (2 * MARGIN_X)

FONT_CANDIDATES = [
    # Windows (Segoe UI / Arial)
    ("C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/segoeuib.ttf"),
    ("C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"),
    # Linux / Ubuntu (GitHub Actions runner)
    (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ),
    (
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ),
    (
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
    ),
]


def _register_unicode_fonts() -> tuple[str, str, bool]:
    """Register a Unicode TTF font pair supporting ₹, €, —, and smart quotes."""
    if "BriefingSans" in pdfmetrics.getRegisteredFontNames():
        return "BriefingSans", "BriefingSans-Bold", True

    for reg_path, bold_path in FONT_CANDIDATES:
        if Path(reg_path).exists() and Path(bold_path).exists():
            pdfmetrics.registerFont(TTFont("BriefingSans", reg_path))
            pdfmetrics.registerFont(TTFont("BriefingSans-Bold", bold_path))
            pdfmetrics.registerFontFamily(
                "BriefingSans",
                normal="BriefingSans",
                bold="BriefingSans-Bold",
                italic="BriefingSans",
                boldItalic="BriefingSans-Bold",
            )
            return "BriefingSans", "BriefingSans-Bold", True

    return "Helvetica", "Helvetica-Bold", False


def _esc(text: str, unicode_ok: bool) -> str:
    if not text:
        return ""
    s = text
    if not unicode_ok:
        s = (
            s.replace("₹", "Rs.")
            .replace("€", "EUR ")
            .replace("—", "--")
            .replace("–", "-")
            .replace("·", "|")
            .replace("•", "*")
            .replace("’", "'")
            .replace("‘", "'")
            .replace("“", '"')
            .replace("”", '"')
        )
        s = s.encode("latin-1", "replace").decode("latin-1")
    return xml_escape(s, {'"': "&quot;", "'": "&apos;"})


def render_pdf_bytes(
    config: dict,
    quotes: list[MarketQuote],
    sections: dict[str, list[Article]],
    section_meta: list[tuple[str, str, str, str]],
    now_ist: datetime,
    format_pub_time_fn,
) -> bytes:
    font_reg, font_bold, unicode_ok = _register_unicode_fonts()
    buf = io.BytesIO()

    date_str = now_ist.strftime("%A, %d %B %Y")
    short_date = now_ist.strftime("%d %b %Y")
    total_stories = sum(len(v) for v in sections.values())

    def _draw_footer(canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#e2e8f0"))
        canvas.setLineWidth(0.6)
        canvas.line(MARGIN_X, 20, MOBILE_PAGE_SIZE[0] - MARGIN_X, 20)
        canvas.setFont(font_reg, 7.5)
        canvas.setFillColor(colors.HexColor("#64748b"))
        canvas.drawString(MARGIN_X, 10, f"Placement Street Briefing  |  {short_date}")
        canvas.drawRightString(
            MOBILE_PAGE_SIZE[0] - MARGIN_X, 10, f"Page {doc.page}"
        )
        canvas.restoreState()

    doc = SimpleDocTemplate(
        buf,
        pagesize=MOBILE_PAGE_SIZE,
        leftMargin=MARGIN_X,
        rightMargin=MARGIN_X,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOTTOM,
        title=f"{config['newsletter_title']} - {short_date}",
        author="Placement Street Briefing",
    )

    # Typography styles tuned for mobile screen readability
    st_kicker = ParagraphStyle(
        "Kicker",
        fontName=font_bold,
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#93c5fd"),
    )
    st_header_title = ParagraphStyle(
        "HeaderTitle",
        fontName=font_bold,
        fontSize=17.5,
        leading=22,
        textColor=colors.white,
        spaceBefore=3,
        spaceAfter=3,
    )
    st_header_sub = ParagraphStyle(
        "HeaderSub",
        fontName=font_reg,
        fontSize=9,
        leading=12.5,
        textColor=colors.HexColor("#cbd5e1"),
    )
    st_block_label = ParagraphStyle(
        "BlockLabel",
        fontName=font_bold,
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor("#475569"),
        spaceBefore=6,
        spaceAfter=5,
    )
    st_quote_cell = ParagraphStyle(
        "QuoteCell",
        fontName=font_reg,
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor("#0f172a"),
    )
    st_cheat_head = ParagraphStyle(
        "CheatHead",
        fontName=font_bold,
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#1d4ed8"),
        spaceAfter=4,
    )
    st_cheat_item = ParagraphStyle(
        "CheatItem",
        fontName=font_reg,
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor("#1e293b"),
        leftIndent=8,
        spaceAfter=3,
    )
    st_meta = ParagraphStyle(
        "Meta",
        fontName=font_reg,
        fontSize=8.2,
        leading=11,
        textColor=colors.HexColor("#64748b"),
        spaceAfter=2,
    )
    st_headline = ParagraphStyle(
        "Headline",
        fontName=font_bold,
        fontSize=11.5,
        leading=15,
        textColor=colors.HexColor("#0f172a"),
        spaceAfter=3,
    )
    st_summary = ParagraphStyle(
        "Summary",
        fontName=font_reg,
        fontSize=9.6,
        leading=13.6,
        textColor=colors.HexColor("#334155"),
        spaceAfter=4,
    )

    story = []

    # 1. Dark Navy Header Banner
    header_box = Table(
        [
            [
                [
                    Paragraph(
                        _esc(f"{date_str.upper()}  ·  {total_stories} CURATED STORIES", unicode_ok),
                        st_kicker,
                    ),
                    Paragraph(_esc(config["newsletter_title"], unicode_ok), st_header_title),
                    Paragraph(_esc(config["newsletter_subtitle"], unicode_ok), st_header_sub),
                ]
            ]
        ],
        colWidths=[CONTENT_WIDTH],
    )
    header_box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#0f172a")),
                ("LEFTPADDING", (0, 0), (-1, -1), 14),
                ("RIGHTPADDING", (0, 0), (-1, -1), 14),
                ("TOPPADDING", (0, 0), (-1, -1), 14),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
                ("ROUNDEDCORNERS", [8, 8, 8, 8]),
            ]
        )
    )
    story.append(header_box)
    story.append(Spacer(1, 10))

    # 2. Previous Close Snapshot (3-column cards)
    if quotes:
        story.append(Paragraph("PREVIOUS CLOSE SNAPSHOT", st_block_label))
        col_w = CONTENT_WIDTH / 3.0
        grid_rows = []
        row_cells = []
        for q in quotes:
            chg_color = "#166534" if q.is_positive else "#991b1b"
            cell_xml = (
                f'<font color="#64748b" size="7.5"><b>{_esc(q.label.upper(), unicode_ok)}</b></font><br/>'
                f'<font color="#0f172a" size="10.5"><b>{_esc(q.value_str, unicode_ok)}</b></font><br/>'
                f'<font color="{chg_color}" size="8.2"><b>{_esc(q.change_str, unicode_ok)}</b></font>'
            )
            row_cells.append(Paragraph(cell_xml, st_quote_cell))
            if len(row_cells) == 3:
                grid_rows.append(row_cells)
                row_cells = []
        if row_cells:
            while len(row_cells) < 3:
                row_cells.append(Paragraph("", st_quote_cell))
            grid_rows.append(row_cells)

        quote_table = Table(grid_rows, colWidths=[col_w, col_w, col_w])
        quote_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
                    ("GRID", (0, 0), (-1, -1), 0.7, colors.HexColor("#e2e8f0")),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                    ("TOPPADDING", (0, 0), (-1, -1), 7),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ]
            )
        )
        story.append(quote_table)
        story.append(Spacer(1, 10))

    # 3. 60-Second GD & Interview Lead-Ins
    short_labels = {
        "company_watch": "Banks",
        "global_macro": "Global Macro",
        "ib_deals": "Deals & IPOs",
        "india_markets": "India",
        "fintech_tech": "FinTech & Tech",
    }
    cheat_flowables = [Paragraph("60-SECOND GD &amp; INTERVIEW LEAD-INS", st_cheat_head)]
    for sec_key, _, _, _ in section_meta:
        if sections.get(sec_key):
            top = sections[sec_key][0]
            bullet_xml = (
                f'• <b>{_esc(short_labels[sec_key], unicode_ok)}:</b> '
                f'{_esc(top.title, unicode_ok)} '
                f'<font color="#64748b" size="8.2">({_esc(top.source, unicode_ok)})</font>'
            )
            cheat_flowables.append(Paragraph(bullet_xml, st_cheat_item))

    if len(cheat_flowables) > 1:
        cheat_box = Table([[cheat_flowables]], colWidths=[CONTENT_WIDTH])
        cheat_box.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#eff6ff")),
                    ("LINEBEFORE", (0, 0), (0, -1), 3.5, colors.HexColor("#2563eb")),
                    ("LEFTPADDING", (0, 0), (-1, -1), 11),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                    ("TOPPADDING", (0, 0), (-1, -1), 9),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
                ]
            )
        )
        story.append(cheat_box)
        story.append(Spacer(1, 12))

    # 4. Five Curated Placement Sections
    for sec_key, sec_title, sec_sub, accent_hex in section_meta:
        articles = sections.get(sec_key, [])
        if not articles:
            continue

        st_sec_title = ParagraphStyle(
            f"SecTitle_{sec_key}",
            fontName=font_bold,
            fontSize=13,
            leading=16.5,
            textColor=colors.HexColor(accent_hex),
            spaceBefore=6,
            spaceAfter=1,
        )
        st_sec_sub = ParagraphStyle(
            f"SecSub_{sec_key}",
            fontName=font_reg,
            fontSize=8,
            leading=11,
            textColor=colors.HexColor("#64748b"),
            spaceAfter=4,
        )

        sec_header = KeepTogether(
            [
                Paragraph(_esc(sec_title, unicode_ok), st_sec_title),
                Paragraph(_esc(sec_sub, unicode_ok), st_sec_sub),
                HRFlowable(
                    width="100%",
                    thickness=1.6,
                    color=colors.HexColor(accent_hex),
                    spaceBefore=1,
                    spaceAfter=7,
                ),
            ]
        )
        story.append(sec_header)

        for idx, art in enumerate(articles):
            meta_parts = []
            if art.bank_label:
                meta_parts.append(
                    f'<font color="{art.badge_fg}"><b>[{_esc(art.bank_label, unicode_ok)}]</b></font>'
                )
            if art.is_extended_window:
                meta_parts.append('<font color="#92400e"><b>[RECENT 48H]</b></font>')
            pub_str = f"{art.source} · {format_pub_time_fn(art.published)}"
            meta_parts.append(_esc(pub_str, unicode_ok))

            safe_url = _esc(art.link, unicode_ok=True)
            headline_xml = (
                f'<link href="{safe_url}" color="#0f172a">'
                f"<b>{_esc(art.title, unicode_ok)}</b></link>"
            )

            card_items = [
                Paragraph("  ".join(meta_parts), st_meta),
                Paragraph(headline_xml, st_headline),
            ]
            if art.summary:
                card_items.append(Paragraph(_esc(art.summary, unicode_ok), st_summary))
            if idx < len(articles) - 1:
                card_items.append(
                    HRFlowable(
                        width="100%",
                        thickness=0.5,
                        color=colors.HexColor("#e2e8f0"),
                        spaceBefore=3,
                        spaceAfter=6,
                    )
                )
            else:
                card_items.append(Spacer(1, 8))

            story.append(KeepTogether(card_items))

    doc.build(story, onFirstPage=_draw_footer, onLaterPages=_draw_footer)
    return buf.getvalue()
