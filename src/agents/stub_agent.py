def stub_agent(classification):
    return {
        "status": "not_implemented",
        "intent": classification.get("intent"),
        "agent": classification.get("agent"),
        "entities": classification.get("entities"),
        "message": "This agent is not implemented in this build."
    }