from src.agents.portfolio_health import portfolio_health_agent
from src.agents.stub_agent import stub_agent


def route(query, classification, user_context):
    agent = classification.get("agent")

    if agent == "portfolio_health":
        return portfolio_health_agent(user_context)

    return stub_agent(classification)