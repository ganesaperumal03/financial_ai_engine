from sqlalchemy import Column, Integer, String, Text, Float
from app.database.db_session import Base

class FinancialReport(Base):
    __tablename__ = "financial_reports"

    id = Column(Integer, primary_key=True)
    company_name = Column(String)
    report_text = Column(Text)
    investment_summary = Column(Text)
    profit_margin = Column(Float)
    debt_ratio = Column(Float)