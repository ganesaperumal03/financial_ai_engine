from pydantic import BaseModel, Field
from typing import List, Optional


# ==============================
# Financial Metrics Schema
# ==============================

class FinancialMetrics(BaseModel):
    revenue: Optional[float] = Field(None, example=1000000000)
    net_profit: Optional[float] = Field(None, example=150000000)
    total_assets: Optional[float] = Field(None, example=5000000000)
    total_liabilities: Optional[float] = Field(None, example=2000000000)
    operating_cash_flow: Optional[float] = Field(None, example=300000000)


# ==============================
# Financial Ratios Schema
# ==============================

class FinancialRatios(BaseModel):
    profit_margin: float
    debt_ratio: float


# ==============================
# Risk Flags Schema
# ==============================

class RiskFlags(BaseModel):
    risks: List[str]


# ==============================
# Final Response Schema
# ==============================

class FinancialAnalysisResponse(BaseModel):
    metrics: FinancialMetrics
    ratios: FinancialRatios
    risks: List[str]
    investment_report: str