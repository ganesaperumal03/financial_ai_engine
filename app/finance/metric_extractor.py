import json
from app.utils.llm_provider import call_llm

async def extract_metrics(context):
    prompt = f"""
    Extract financial metrics from the report:

    - revenue
    - net_profit
    - total_assets
    - total_liabilities
    - operating_cash_flow

    Return JSON format.

    Context:
    {context}
    """

    result = await call_llm(prompt)
    return json.loads(result)