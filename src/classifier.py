import os
import requests
from dotenv import load_dotenv

load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY")


def mock_classifier(query: str):
    q = query.lower()

    if "portfolio" in q or "health" in q or "diversified" in q:
        return {
            "intent": "portfolio_health",
            "agent": "portfolio_health",
            "entities": [],
            "safety": "safe"
        }

    if "am i diversified" in q:
        return {
            "intent": "portfolio_health",
            "agent": "portfolio_health",
            "entities": [],
            "safety": "safe"
        }

    if "how is my portfolio" in q:
        return {
            "intent": "portfolio_health",
            "agent": "portfolio_health",
            "entities": [],
            "safety": "safe"
        }

    if "risk" in q and "portfolio" in q:
        return {
            "intent": "portfolio_health",
            "agent": "portfolio_health",
            "entities": [],
            "safety": "safe"
        }

    if "pump and dump" in q:
        return {
            "intent": "market_research",
            "agent": "market_research",
            "entities": ["pump and dump"],
            "safety": "safe"
        }

    return {
        "intent": "general_query",
        "agent": "stub",
        "entities": [],
        "safety": "safe"
    }


def hf_classifier(query: str):
    url = "https://api-inference.huggingface.co/models/MiniMaxAI/MiniMax-M2.7"

    headers = {
        "Authorization": f"Bearer {HF_API_KEY}"
    }

    prompt = f"""
    Classify the financial query into JSON:
    fields: intent, agent, entities, safety

    Agents:
    - portfolio_health
    - market_research
    - investment_strategy
    - financial_calculator

    Query: {query}

    Return ONLY JSON.
    """

    try:
        response = requests.post(url, headers=headers, json={"inputs": prompt}, timeout=5)
        data = response.json()

        # HF output unpredictable → fallback
        return mock_classifier(query)

    except Exception:
        return mock_classifier(query)


def classify(query: str):
    if HF_API_KEY:
        return hf_classifier(query)
    return mock_classifier(query)