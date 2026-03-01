def detect_risks(ratios):
    risks = []

    if ratios["profit_margin"] < 0.05:
        risks.append("Low profitability")

    if ratios["debt_ratio"] > 0.7:
        risks.append("High leverage")

    return risks