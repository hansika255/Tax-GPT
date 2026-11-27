from fastapi import APIRouter, Depends

from app.core.database import get_database
from app.core.deps import get_current_user
from app.models.user import UserInDB
from app.repositories.tax_calculation_repository import TaxCalculationRepository
from app.schemas.tax_calculator import TaxCalculatorRequest, TaxCalculatorResponse
from app.services.tax_engine.engine import calculate_tax_comparison

router = APIRouter()


@router.post("/calculate", response_model=TaxCalculatorResponse)
async def calculate_tax(
    payload: TaxCalculatorRequest,
    current_user: UserInDB = Depends(get_current_user),
    db=Depends(get_database),
):
    result = calculate_tax_comparison(payload)

    # Persist a snapshot so the dashboard (Phase 4) reflects the latest calculation.
    repo = TaxCalculationRepository(db)
    await repo.upsert(
        current_user.id,
        result.financial_year,
        {
            "user_id": current_user.id,
            "financial_year": result.financial_year,
            "gross_income": result.old_regime.gross_income,
            "total_deductions": result.old_regime.total_deductions,
            "taxable_income_old_regime": result.old_regime.taxable_income,
            "taxable_income_new_regime": result.new_regime.taxable_income,
            "tax_payable_old_regime": result.old_regime.total_tax_payable,
            "tax_payable_new_regime": result.new_regime.total_tax_payable,
            "recommended_regime": result.recommended_regime,
            "tds_paid": payload.tds_paid,
            "refund_estimate": result.refund_estimate,
            "profile_completion_percent": 100,
        },
    )

    return result
