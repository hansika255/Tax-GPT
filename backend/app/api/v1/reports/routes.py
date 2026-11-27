from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import Response

from app.core.database import get_database
from app.core.deps import get_current_user
from app.models.user import UserInDB
from app.repositories.document_repository import DocumentRepository
from app.repositories.recommendation_repository import RecommendationRepository
from app.repositories.tax_report_repository import TaxReportRepository
from app.schemas.tax_report import GenerateReportRequest, TaxReportDetail, TaxReportSummary
from app.services.reports.excel_generator import generate_excel_report
from app.services.reports.pdf_generator import generate_pdf_report
from app.services.reports.report_service import ReportService

router = APIRouter()


def _get_service(db=Depends(get_database)) -> ReportService:
    return ReportService(TaxReportRepository(db), DocumentRepository(db), RecommendationRepository(db))


def _get_repo(db=Depends(get_database)) -> TaxReportRepository:
    return TaxReportRepository(db)


@router.post("/generate", response_model=TaxReportDetail, status_code=status.HTTP_201_CREATED)
async def generate_report(
    payload: GenerateReportRequest,
    current_user: UserInDB = Depends(get_current_user),
    service: ReportService = Depends(_get_service),
):
    report = await service.generate_report(current_user.id, payload.calculation_input)
    return TaxReportDetail(
        id=report.id,
        financial_year=report.financial_year,
        calculation_result=report.calculation_result,
        missing_documents=report.missing_documents,
        recommended_actions=report.recommended_actions,
        generated_at=report.generated_at,
    )


@router.get("", response_model=list[TaxReportSummary])
async def list_reports(current_user: UserInDB = Depends(get_current_user), repo: TaxReportRepository = Depends(_get_repo)):
    reports = await repo.list_for_user(current_user.id)
    return [
        TaxReportSummary(
            id=r.id,
            financial_year=r.financial_year,
            recommended_regime=r.calculation_result["recommended_regime"],
            total_tax_payable=(
                r.calculation_result["old_regime"]["total_tax_payable"]
                if r.calculation_result["recommended_regime"] == "old"
                else r.calculation_result["new_regime"]["total_tax_payable"]
            ),
            generated_at=r.generated_at,
        )
        for r in reports
    ]


@router.get("/{report_id}", response_model=TaxReportDetail)
async def get_report(
    report_id: str,
    current_user: UserInDB = Depends(get_current_user),
    repo: TaxReportRepository = Depends(_get_repo),
):
    report = await repo.get_by_id(report_id, current_user.id)
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report not found")
    return TaxReportDetail(
        id=report.id,
        financial_year=report.financial_year,
        calculation_result=report.calculation_result,
        missing_documents=report.missing_documents,
        recommended_actions=report.recommended_actions,
        generated_at=report.generated_at,
    )


@router.get("/{report_id}/pdf")
async def download_report_pdf(
    report_id: str,
    current_user: UserInDB = Depends(get_current_user),
    repo: TaxReportRepository = Depends(_get_repo),
):
    report = await repo.get_by_id(report_id, current_user.id)
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report not found")

    pdf_bytes = generate_pdf_report(report, current_user.full_name)
    filename = f"TaxGPT-Report-FY{report.financial_year}.pdf"
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.get("/{report_id}/excel")
async def download_report_excel(
    report_id: str,
    current_user: UserInDB = Depends(get_current_user),
    repo: TaxReportRepository = Depends(_get_repo),
):
    report = await repo.get_by_id(report_id, current_user.id)
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report not found")

    excel_bytes = generate_excel_report(report, current_user.full_name)
    filename = f"TaxGPT-Report-FY{report.financial_year}.xlsx"
    return Response(
        content=excel_bytes,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
