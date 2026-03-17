def generate_report(data, analysis, news, ai):
    report = f"""
================================
STOCK ANALYSIS REPORT
================================

Company: {data['name']}
Sector: {data['sector']}

Market Cap: {data['market_cap']}
PE Ratio: {data['pe_ratio']}

Financial Analysis
Profit Margin: {analysis['profit_margin']}%
Valuation: {analysis['valuation']}

Recent News:
"""

    for n in news:
        report += f"- {n}\n"

    report += "\nAI Insights\nStrengths:\n"
    for s in ai["strengths"]:
        report += f"• {s}\n"

    report += "\nRisks:\n"
    for r in ai["risks"]:
        report += f"• {r}\n"

    report += f"\nRecommendation: {ai['recommendation']}\n"

    return report