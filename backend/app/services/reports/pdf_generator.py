"""
Generates a formatted PDF tax report using reportlab. Returns raw bytes so the API
route can stream them directly without touching the filesystem.
"""
import io
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from app.models.tax_report import TaxReportInDB

BRAND_COLOR = colors.HexColor("#3b6fed")
MUTED_COLOR = colors.HexColor("#64748b")


def _format_inr(value: float) -> str:
    return f"Rs. {value:,.0f}"


def generate_pdf_report(report: TaxReportInDB, user_name: str) -> bytes:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, topMargin=20 * mm, bottomMargin=20 * mm)
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle("TitleStyle", parent=styles["Title"], textColor=BRAND_COLOR, fontSize=22)
    heading_style = ParagraphStyle("HeadingStyle", parent=styles["Heading2"], textColor=BRAND_COLOR, spaceBefore=16, spaceAfter=8)
    meta_style = ParagraphStyle("MetaStyle", parent=styles["Normal"], textColor=MUTED_COLOR, fontSize=9)
    body_style = styles["Normal"]

    result = report.calculation_result
    old = result["old_regime"]
    new = result["new_regime"]
    recommended_key = result["recommended_regime"]
    recommended = old if recommended_key == "old" else new

    elements = []

    elements.append(Paragraph("TaxGPT — Tax Report", title_style))
    elements.append(
        Paragraph(
            f"{user_name} &nbsp;|&nbsp; FY {report.financial_year} &nbsp;|&nbsp; "
            f"Generated {report.generated_at.strftime('%d %b %Y')}",
            meta_style,
        )
    )
    elements.append(Spacer(1, 12))

    # --- Recommendation banner ---
    elements.append(
        Paragraph(
            f"<b>{'Old' if recommended_key == 'old' else 'New'} Regime recommended</b> — "
            f"estimated tax payable: {_format_inr(recommended['total_tax_payable'])}",
            ParagraphStyle("Banner", parent=body_style, textColor=colors.white, backColor=BRAND_COLOR, borderPadding=8),
        )
    )

    # --- Income summary ---
    elements.append(Paragraph("Income Summary", heading_style))
    income_table_data = [
        ["", "Old Regime", "New Regime"],
        ["Gross Income", _format_inr(old["gross_income"]), _format_inr(new["gross_income"])],
        ["Total Deductions", _format_inr(old["total_deductions"]), _format_inr(new["total_deductions"])],
        ["Taxable Income", _format_inr(old["taxable_income"]), _format_inr(new["taxable_income"])],
    ]
    elements.append(_styled_table(income_table_data))

    # --- Deductions breakdown (old regime) ---
    elements.append(Paragraph("Deductions Applied (Old Regime)", heading_style))
    deduction_rows = [["Deduction", "Amount"]]
    for key, value in old["deduction_breakdown"].items():
        if value and value > 0:
            deduction_rows.append([key.replace("_", " ").title(), _format_inr(value)])
    if len(deduction_rows) == 1:
        deduction_rows.append(["No deductions applied", "-"])
    elements.append(_styled_table(deduction_rows))

    # --- Tax payable breakdown ---
    elements.append(Paragraph("Tax Payable Breakdown", heading_style))
    tax_rows = [
        ["", "Old Regime", "New Regime"],
        ["Slab Tax", _format_inr(old["slab_tax"]), _format_inr(new["slab_tax"])],
        ["Rebate (87A)", _format_inr(old["rebate_87a"]), _format_inr(new["rebate_87a"])],
        ["Surcharge", _format_inr(old["surcharge"]), _format_inr(new["surcharge"])],
        ["Cess", _format_inr(old["cess"]), _format_inr(new["cess"])],
        ["Capital Gains Tax", _format_inr(old["capital_gains_tax"]), _format_inr(new["capital_gains_tax"])],
        ["Total Tax Payable", _format_inr(old["total_tax_payable"]), _format_inr(new["total_tax_payable"])],
    ]
    elements.append(_styled_table(tax_rows, highlight_last_row=True))

    # --- Refund estimate ---
    elements.append(Paragraph("Refund Estimate", heading_style))
    elements.append(Paragraph(_format_inr(result["savings_by_recommended"]) + " saved by choosing the recommended regime.", body_style))
    elements.append(Paragraph(f"Estimated refund: {_format_inr(result['refund_estimate'])}", body_style))

    # --- Missing documents ---
    elements.append(Paragraph("Missing Documents", heading_style))
    if report.missing_documents:
        for item in report.missing_documents:
            elements.append(Paragraph(f"&bull; {item}", body_style))
    else:
        elements.append(Paragraph("No missing documents detected.", body_style))

    # --- Recommended actions ---
    elements.append(Paragraph("Recommended Actions", heading_style))
    for action in report.recommended_actions:
        elements.append(Paragraph(f"&bull; {action}", body_style))

    elements.append(Spacer(1, 20))
    elements.append(
        Paragraph(
            "This report is generated by TaxGPT for informational purposes and does not constitute "
            "professional tax advice. Please verify figures against official documents and consult a "
            "chartered accountant for complex situations.",
            meta_style,
        )
    )

    doc.build(elements)
    return buffer.getvalue()


def _styled_table(data: list[list[str]], highlight_last_row: bool = False) -> Table:
    table = Table(data, hAlign="LEFT", colWidths=None)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), BRAND_COLOR),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#e2e8f0")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]
    if highlight_last_row:
        style.append(("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"))
        style.append(("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#eef4ff")))
    table.setStyle(TableStyle(style))
    return table
