from src.classifier import classify


def test_portfolio_routing():
    res = classify("check my portfolio health")
    assert res["agent"] == "portfolio_health"