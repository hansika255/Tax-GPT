from app.repositories.document_repository import DocumentRepository
from app.repositories.recommendation_repository import RecommendationRepository
from app.repositories.tax_report_repository import TaxReportRepository
from app.schemas.tax_calculator import TaxCalculatorRequest
from app.services.reports.report_data_service import build_recommended_actions, detect_missing_documents
from app.services.tax_engine.engine import calculate_tax_comparison


class ReportService:
    def __init__(
        self,
        report_repo: TaxReportRepository,
        document_repo: DocumentRepository,
        recommendation_repo: RecommendationRepository,
    ):
        self.report_repo = report_repo
        self.document_repo = document_repo
        self.recommendation_repo = recommendation_repo

    async def generate_report(self, user_id: str, calculation_input: TaxCalculatorRequest):
        result = calculate_tax_comparison(calculation_input)

        missing_documents = await detect_missing_documents(calculation_input, self.document_repo, user_id)
        recommended_actions = await build_recommended_actions(
            result, missing_documents, self.recommendation_repo, user_id
        )

        report = await self.report_repo.create(
            {
                "user_id": user_id,
                "financial_year": result.financial_year,
                "calculation_input": calculation_input.model_dump(),
                "calculation_result": result.model_dump(),
                "missing_documents": missing_documents,
                "recommended_actions": recommended_actions,
            }
        )
        return report
