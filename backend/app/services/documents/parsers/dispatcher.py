from app.models.document import DocumentType
from app.services.documents.parsers.ais_tis_parser import parse_ais_tis
from app.services.documents.parsers.bank_statement_parser import parse_bank_statement_csv, parse_bank_statement_pdf
from app.services.documents.parsers.capital_gains_parser import parse_capital_gains_report
from app.services.documents.parsers.form16_parser import parse_form_16
from app.services.documents.parsers.investment_proof_parser import parse_investment_proof
from app.services.documents.parsers.salary_slip_parser import parse_salary_slip


def parse_document(
    document_type: DocumentType, text: str, tables: list[list[list[str]]], is_csv: bool
) -> dict:
    if document_type == DocumentType.FORM_16:
        return parse_form_16(text)
    if document_type == DocumentType.SALARY_SLIP:
        return parse_salary_slip(text)
    if document_type in (DocumentType.AIS, DocumentType.TIS):
        return parse_ais_tis(text, tables)
    if document_type == DocumentType.BANK_STATEMENT:
        return parse_bank_statement_csv(text) if is_csv else parse_bank_statement_pdf(text, tables)
    if document_type == DocumentType.INVESTMENT_PROOF:
        return parse_investment_proof(text)
    if document_type == DocumentType.CAPITAL_GAINS_REPORT:
        return parse_capital_gains_report(text)

    return {"fields": {}, "warnings": ["This document type doesn't have automatic field extraction yet."]}
