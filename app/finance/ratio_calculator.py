def calculate_ratios(metrics):
    revenue = metrics.get("revenue", 0)
    net_profit = metrics.get("net_profit", 0)
    total_assets = metrics.get("total_assets", 0)
    liabilities = metrics.get("total_liabilities", 0)

    return {
        "profit_margin": net_profit / revenue if revenue else 0,
        "debt_ratio": liabilities / total_assets if total_assets else 0
    }