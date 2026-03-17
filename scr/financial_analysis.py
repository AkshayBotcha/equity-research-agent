def analyze_financials(data):
    revenue = data.get("revenue")
    profit = data.get("profit")
    pe = data.get("pe_ratio")

    # Profit margin
    profit_margin = None
    if revenue and profit:
        profit_margin = round((profit / revenue) * 100, 2)

    # Valuation logic
    if pe is None:
        valuation = "Unknown"
    elif pe < 15:
        valuation = "Undervalued"
    elif pe < 30:
        valuation = "Fairly Valued"
    else:
        valuation = "Overvalued"

    return {
        "profit_margin": profit_margin,
        "valuation": valuation
    }