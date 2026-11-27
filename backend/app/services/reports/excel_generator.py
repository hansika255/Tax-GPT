"""
Generates a multi-sheet Excel workbook (Summary, Deductions, Slab Breakdown) for a
tax report using openpyxl. Returns raw bytes for direct streaming.
"""
import io

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from app.models.tax_report import TaxReportInDB

HEADER_FILL = PatternFill(start_color="3B6FED", end_color="3B6FED", fill_type="solid")
HEADER_FONT = Font(color="FFFFFF", bold=True)
BOLD_FONT = Font(bold=True)


def _write_header_row(ws, row: int, headers: list[str]) -> None:
    for col, header in enumerate(headers, start=1):
        cell = ws.cell(row=row, column=col, value=header)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="left")


def _autofit_columns(ws) -> None:
    for col_cells in ws.columns:
        length = max((len(str(cell.value)) for cell in col_cells if cell.value is not None), default=10)
        ws.column_dimensions[get_column_letter(col_cells[0].column)].width = min(max(length + 2, 12), 45)


def generate_excel_report(report: TaxReportInDB, user_name: str) -> bytes:
    result = report.calculation_result
    old = result["old_regime"]
    new = result["new_regime"]

    wb = Workbook()

    # --- Summary sheet ---
    ws = wb.active
    ws.title = "Summary"
    ws.append(["TaxGPT Tax Report"])
    ws["A1"].font = Font(size=16, bold=True, color="3B6FED")
    ws.append([f"{user_name} | FY {report.financial_year} | Generated {report.generated_at.strftime('%d %b %Y')}"])
    ws.append([])

    _write_header_row(ws, 4, ["Metric", "Old Regime", "New Regime"])
    rows = [
        ("Gross Income", old["gross_income"], new["gross_income"]),
        ("Total Deductions", old["total_deductions"], new["total_deductions"]),
        ("Taxable Income", old["taxable_income"], new["taxable_income"]),
        ("Slab Tax", old["slab_tax"], new["slab_tax"]),
        ("Rebate (87A)", old["rebate_87a"], new["rebate_87a"]),
        ("Surcharge", old["surcharge"], new["surcharge"]),
        ("Cess", old["cess"], new["cess"]),
        ("Capital Gains Tax", old["capital_gains_tax"], new["capital_gains_tax"]),
        ("Total Tax Payable", old["total_tax_payable"], new["total_tax_payable"]),
    ]
    for r, (label, old_val, new_val) in enumerate(rows, start=5):
        ws.cell(row=r, column=1, value=label)
        ws.cell(row=r, column=2, value=old_val)
        ws.cell(row=r, column=3, value=new_val)
    last_row = 4 + len(rows)
    ws.cell(row=last_row, column=1).font = BOLD_FONT
    ws.cell(row=last_row, column=2).font = BOLD_FONT
    ws.cell(row=last_row, column=3).font = BOLD_FONT

    ws.append([])
    ws.append(["Recommended Regime", "Old" if result["recommended_regime"] == "old" else "New"])
    ws.append(["Savings vs. other regime", result["savings_by_recommended"]])
    ws.append(["Refund Estimate", result["refund_estimate"]])
    _autofit_columns(ws)

    # --- Deductions sheet ---
    ws2 = wb.create_sheet("Deductions")
    _write_header_row(ws2, 1, ["Deduction", "Amount (Old Regime)"])
    row = 2
    for key, value in old["deduction_breakdown"].items():
        if value and value > 0:
            ws2.cell(row=row, column=1, value=key.replace("_", " ").title())
            ws2.cell(row=row, column=2, value=value)
            row += 1
    _autofit_columns(ws2)

    # --- Slab breakdown sheet ---
    ws3 = wb.create_sheet("Slab Breakdown")
    _write_header_row(ws3, 1, ["Regime", "From", "To", "Rate", "Taxable Amount", "Tax"])
    row = 2
    for regime_name, regime in (("Old", old), ("New", new)):
        for slab in regime["slab_breakdown"]:
            ws3.cell(row=row, column=1, value=regime_name)
            ws3.cell(row=row, column=2, value=slab["from_amount"])
            ws3.cell(row=row, column=3, value=slab["to_amount"] if slab["to_amount"] is not None else "Above")
            ws3.cell(row=row, column=4, value=f"{slab['rate'] * 100:.0f}%")
            ws3.cell(row=row, column=5, value=slab["taxable_amount"])
            ws3.cell(row=row, column=6, value=slab["tax"])
            row += 1
    _autofit_columns(ws3)

    # --- Action items sheet ---
    ws4 = wb.create_sheet("Action Items")
    _write_header_row(ws4, 1, ["Missing Documents"])
    for r, item in enumerate(report.missing_documents, start=2):
        ws4.cell(row=r, column=1, value=item)
    next_row = len(report.missing_documents) + 3
    _write_header_row(ws4, next_row, ["Recommended Actions"])
    for r, action in enumerate(report.recommended_actions, start=next_row + 1):
        ws4.cell(row=r, column=1, value=action)
    _autofit_columns(ws4)

    buffer = io.BytesIO()
    wb.save(buffer)
    return buffer.getvalue()
