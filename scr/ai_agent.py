def generate_ai_insights(data, analysis, news):
    strengths = []
    risks = []

    # Strengths
    if analysis["profit_margin"] and analysis["profit_margin"] > 20:
        strengths.append("Strong profitability")

    if data["market_cap"] and data["market_cap"] > 1e11:
        strengths.append("Large market presence")

    # Risks
    if analysis["valuation"] == "Overvalued":
        risks.append("Stock may be overpriced")

    if analysis["profit_margin"] and analysis["profit_margin"] < 10:
        risks.append("Low profit margins")

    # News sentiment (basic)
    if any("drop" in n.lower() for n in news):
        risks.append("Negative news sentiment")

    if any("growth" in n.lower() for n in news):
        strengths.append("Positive growth news")

    return {
        "strengths": strengths,
        "risks": risks,
        "recommendation": "Hold" if "Overvalued" in analysis["valuation"] else "Buy"
    }