"""
Enriches a computed tax calculation with two things a raw calculator result doesn't
know about: which supporting documents the user hasn't uploaded yet, and what actions
would help them (drawn from stored AI recommendations plus a few rule-based nudges).
"""
from app.models.document import DocumentType
from app.repositories.document_repository import DocumentRepository
from app.repositories.recommendation_repository import RecommendationRepository
from app.schemas.tax_calculator import TaxCalculatorRequest, TaxCalculatorResponse


async def detect_missing_documents(
    payload: TaxCalculatorRequest, document_repo: DocumentRepository, user_id: str
) -> list[str]:
    uploaded = await document_repo.list_all_for_user(user_id)
    uploaded_types = {d.document_type for d in uploaded}

    missing: list[str] = []

    if payload.annual_gross_salary > 0 and DocumentType.FORM_16 not in uploaded_types:
        missing.append("Form 16 — needed to verify your salary and TDS figures against employer records.")

    if payload.investments_80c > 0 and DocumentType.INVESTMENT_PROOF not in uploaded_types:
        missing.append("Investment proof — required to substantiate your Section 80C claim.")

    if (payload.stcg_equity > 0 or payload.ltcg_equity > 0) and DocumentType.CAPITAL_GAINS_REPORT not in uploaded_types:
        missing.append("Capital gains report — needed to reconcile your STCG/LTCG figures with broker records.")

    if payload.tds_paid > 0 and not ({DocumentType.FORM_16, DocumentType.AIS, DocumentType.TIS} & uploaded_types):
        missing.append("AIS/TIS or Form 16 — needed to verify the TDS amount you've entered.")

    if payload.home_loan_interest > 0 and DocumentType.INVESTMENT_PROOF not in uploaded_types:
        missing.append("Home loan interest certificate — required to substantiate your Section 24(b) claim.")

    return missing


async def build_recommended_actions(
    result: TaxCalculatorResponse,
    missing_documents: list[str],
    recommendation_repo: RecommendationRepository,
    user_id: str,
) -> list[str]:
    actions: list[str] = []

    if missing_documents:
        actions.append(f"Upload {len(missing_documents)} missing document(s) before filing to avoid discrepancies.")

    if result.recommended_regime == "old" and result.old_regime.total_deductions < 150_000:
        actions.append(
            "You're under the ₹1,50,000 Section 80C limit — consider ELSS, PPF, or additional EPF "
            "contributions to reduce taxable income further under the old regime."
        )

    if result.refund_estimate > 0:
        actions.append(f"File your return to claim your estimated refund of ₹{result.refund_estimate:,.0f}.")
    elif result.refund_estimate == 0 and (result.old_regime.total_tax_payable > 0 or result.new_regime.total_tax_payable > 0):
        tax_due = min(result.old_regime.total_tax_payable, result.new_regime.total_tax_payable)
        actions.append(f"Ensure any tax due beyond TDS already paid (up to ₹{tax_due:,.0f}) is settled before filing.")

    ai_recommendations = await recommendation_repo.list_active_for_user(user_id, limit=3)
    for rec in ai_recommendations:
        actions.append(f"{rec.title}: {rec.description}")

    actions.append("File your ITR by July 31st to avoid late fees under Section 234F.")

    return actions
