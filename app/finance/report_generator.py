from app.utils.llm_provider import call_llm

async def generate_report(metrics, ratios, risks):
    prompt = f"""
    Generate a professional investment analysis report.

    Metrics:
    {metrics}

    Ratios:
    {ratios}

    Risks:
    {risks}

    Provide recommendation.
    """

    return await call_llm(prompt)