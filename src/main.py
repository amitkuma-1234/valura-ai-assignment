from fastapi import FastAPI
from sse_starlette.sse import EventSourceResponse
import asyncio
import json
from src.safety_guard import safety_check
from src.classifier import classify
from src.router import route
import asyncio
app = FastAPI()


@app.get("/query")
async def query(q: str):

    safety = safety_check(q)
    if safety["blocked"]:
        async def blocked_stream():
            yield {"event": "error", "data": safety["message"]}
        return EventSourceResponse(blocked_stream())

    classification = classify(q)

    user_context = {
        "portfolio": [
            {"symbol": "AAPL", "value": 7000},
            {"symbol": "TSLA", "value": 3000}
        ]
    }

    result = await asyncio.wait_for(
    asyncio.to_thread(route, q, classification, user_context),
    timeout=5
)

    async def event_stream():
        yield {"event": "start", "data": "Processing"}
        await asyncio.sleep(0.3)

        yield {"event": "classification", "data": str(classification)}
        await asyncio.sleep(0.3)

        yield {"event": "result", "data": json.dumps(result)}
        yield {"event": "end", "data": "done"}

    return EventSourceResponse(event_stream())