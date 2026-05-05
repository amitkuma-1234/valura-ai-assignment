from src.agents.portfolio_health import portfolio_health_agent


def test_empty_portfolio():
    res = portfolio_health_agent({"portfolio": []})
    assert "message" in res


def test_non_empty_portfolio():
    res = portfolio_health_agent({
        "portfolio": [
            {"symbol": "AAPL", "value": 8000},
            {"symbol": "TSLA", "value": 2000}
        ]
    })
    assert "concentration_risk" in res