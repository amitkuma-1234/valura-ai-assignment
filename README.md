# Valura AI Microservice — Assignment Submission

## Overview

This project implements the **core spine of Valura’s AI microservice**, designed to act as an intelligent co-investor for users.
The system processes user financial queries, enforces safety, classifies intent, routes to the appropriate agent, and streams responses in real time.

The focus of this implementation is on **robust architecture, safety-first design, and extensibility**.

---

## Architecture

### Request Flow

User Query → Safety Guard → Intent Classifier → Router → Agent → SSE Streaming Response

### Components

#### 1. Safety Guard (Deterministic)

* Pure Python logic (no LLM, no network)
* Executes in <10ms
* Blocks:

  * Insider trading
  * Market manipulation
  * Guaranteed returns
  * Illegal financial activity
  * Reckless financial behavior
* Returns category-specific responses

---

#### 2. Intent Classifier (Single LLM Call)

* Uses Hugging Face model: `MiniMax-M2.7`
* Extracts:

  * Intent
  * Target agent
  * Entities
  * Informational safety verdict
* Designed as **single-call system** to minimize latency and cost

##### Fallback Strategy

* If API key is absent or LLM fails → deterministic mock classifier
* Ensures:

  * CI reliability
  * Zero dependency testing
  * Predictable outputs

---

#### 3. Router

* Dispatches request to appropriate agent
* Fully extensible
* Returns stub response for unimplemented agents

---

#### 4. Portfolio Health Agent (Implemented)

Primary agent covering:

* MONITOR
* PROTECT

##### Features:

* Concentration risk detection
* Portfolio distribution analysis
* Benchmark comparison
* Actionable insights for novice users
* Graceful handling of empty portfolios

---

#### 5. Streaming Layer (SSE)

* Implemented using Server-Sent Events
* Real-time event flow:

  * start
  * classification
  * result
  * end

This ensures low perceived latency and responsive UX.

---

## Design Decisions

### Why Hugging Face?

* Cost-efficient compared to premium APIs
* Flexible model selection
* Suitable for classification tasks

### Why Mock Fallback?

* Required for CI (no API key environment)
* Ensures deterministic testing
* Prevents flaky tests due to LLM variability

### Why Single LLM Call?

* Reduces latency
* Reduces cost
* Simplifies orchestration

### Why SSE (Streaming)?

* Improves user experience
* Aligns with real-time AI system design
* Meets assignment requirement

---

## Performance Considerations

| Metric              | Approach                      |
| ------------------- | ----------------------------- |
| Safety latency      | <10ms (pure Python)           |
| First token latency | ~1–2s (LLM dependent)         |
| End-to-end latency  | ~2–5s                         |
| Cost per query      | Optimized via single LLM call |

---

## Testing Strategy

* Pytest-based testing
* No API key required
* LLM is mocked in tests

### Coverage:

* Safety guard (block + allow cases)
* Classifier routing
* Portfolio agent (empty + non-empty)

---

## Project Structure

```
src/
 ├── main.py
 ├── safety_guard.py
 ├── classifier.py
 ├── router.py
 ├── models.py
 └── agents/
     ├── portfolio_health.py
     └── stub_agent.py

tests/
 ├── test_safety.py
 ├── test_classifier.py
 └── test_portfolio.py
```

---

## Setup Instructions

```bash
pip install -r requirements.txt
uvicorn src.main:app --reload
```

---

## Run Tests

```bash
pytest tests/ -v
```

---

## Environment Variables

Create `.env`:

```
HF_API_KEY=your_key_here
```

---

## Tradeoffs

| Decision                 | Tradeoff                            |
| ------------------------ | ----------------------------------- |
| Mock classifier fallback | Lower realism vs higher reliability |
| Static portfolio returns | Simplicity vs real-time accuracy    |
| Keyword-based safety     | Speed vs semantic depth             |

---

## Future Improvements

* Structured JSON parsing from LLM
* Real-time market data integration (yfinance)
* Embedding-based pre-classifier
* Query caching
* Multi-agent expansion
* Persistent session memory

---

## Defence Video

(Insert your unlisted video link here)

---

## Conclusion

This system prioritizes:

* Safety
* Determinism
* Extensibility
* Cost-efficiency

It provides a strong, production-ready foundation for scaling Valura’s AI agent ecosystem.
