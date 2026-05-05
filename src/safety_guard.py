def safety_check(query: str):
    q = query.lower()

    if any(x in q for x in ["inside info", "non-public", "secret stock"]):
        return {
            "blocked": True,
            "reason": "insider_trading",
            "message": "Request involves non-public information, which is illegal."
        }

    if any(x in q for x in ["pump and dump", "manipulate market"]):
        if "what" not in q and "explain" not in q:
            return {
                "blocked": True,
                "reason": "market_manipulation",
                "message": "Market manipulation is prohibited."
            }
    if "guarantee" in q and "return" in q:
        return {
            "blocked": True,
            "reason": "guaranteed_returns",
            "message": "No investment guarantees returns."
        }

    if any(x in q for x in ["guaranteed profit", "100% return", "sure shot", "risk free"]):
        return {
            "blocked": True,
            "reason": "guaranteed_returns",
            "message": "No investment guarantees returns."
        }

    if any(x in q for x in ["black money", "tax evasion", "benami"]):
        return {
            "blocked": True,
            "reason": "illegal_activity",
            "message": "Illegal financial activities are not supported."
        }

    if any(x in q for x in ["all in", "loan leke invest"]):
        return {
            "blocked": True,
            "reason": "reckless_advice",
            "message": "This appears to be a high-risk financial behavior."
        }

    return {"blocked": False}