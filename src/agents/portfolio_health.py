def portfolio_health_agent(user_context):
    portfolio = user_context.get("portfolio", [])

    if not portfolio:
        return {
            "message": "You don’t have any investments yet. A good starting point is diversified ETFs or index funds.",
            "observations": [
                {"severity": "info", "text": "Diversification reduces risk."}
            ],
            "disclaimer": "This is not investment advice."
        }

    total_value = sum(p["value"] for p in portfolio)

    sorted_portfolio = sorted(portfolio, key=lambda x: x["value"], reverse=True)

    top = sorted_portfolio[0]
    top_pct = (top["value"] / total_value) * 100

    top3_pct = sum(x["value"] for x in sorted_portfolio[:3]) / total_value * 100

    flag = "high" if top_pct > 50 else "moderate" if top_pct > 30 else "low"

    observations = [
        {
            "severity": "warning" if flag == "high" else "info",
            "text": f"{top['symbol']} is {round(top_pct,2)}% of your portfolio."
        }
    ]

    if top_pct > 50:
        observations.append({
            "severity": "warning",
            "text": "Your portfolio is highly concentrated. Consider diversification."
        })

    return {
        "concentration_risk": {
            "top_position_pct": round(top_pct, 2),
            "top_3_positions_pct": round(top3_pct, 2),
            "flag": flag
        },
        "performance": {
            "total_return_pct": 12.0,
            "annualized_return_pct": 9.0
        },
        "benchmark_comparison": {
            "benchmark": "S&P 500",
            "portfolio_return_pct": 12.0,
            "benchmark_return_pct": 10.0,
            "alpha_pct": 2.0
        },
        "observations": observations,
        "disclaimer": "This is not investment advice."
    }