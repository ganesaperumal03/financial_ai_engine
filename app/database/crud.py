from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models import FinancialReport


async def create_financial_report(
    db: AsyncSession,
    company_name: str,
    report_text: str,
    investment_summary: str,
    profit_margin: float,
    debt_ratio: float
):
    db_report = FinancialReport(
        company_name=company_name,
        report_text=report_text,
        investment_summary=investment_summary,
        profit_margin=profit_margin,
        debt_ratio=debt_ratio
    )

    db.add(db_report)
    await db.commit()
    await db.refresh(db_report)

    return db_report


async def get_financial_report(db: AsyncSession, report_id: int):
    result = await db.get(FinancialReport, report_id)
    return result