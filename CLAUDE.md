# Project Overview
**Name:** aiMessage (Omni-Domain Copilot)
**Description:** A domain-agnostic, multi-agent assistant living entirely inside iMessage. It transforms unstructured natural language texts into structured data using a LangGraph Supervisor routing to specialized sub-graphs. 
**MVP Focus:** Fitness and competitive bodybuilding (logging sets, reps, weight, and managing fatigue).
**Primary Goal:** Zero UX friction. Must feel like texting a human coach.
**Key Optimization:** **Latency & Cost.** End-to-end processing under 3 seconds using fast open-source LLM inference.

## Tech Stack
* **Language:** Python 3.11+
* **API Framework:** FastAPI (async required)
* **Orchestration:** LangGraph (StateGraph) & LangChain Core
* **Validation:** Pydantic v2 
* **Database:** PostgreSQL (via Supabase) + SQLModel/SQLAlchemy 2.0
* **Integrations:** Twilio API (Webhooks/SMS)
* **LLM Provider:** Open-weight models (e.g., Llama 3.3, Qwen) via high-speed, low-cost APIs (Groq, Together AI). Local development via Ollama.

## Architecture & Agent Topology
The application follows a semantic routing pattern:
1. **Webhook Layer:** Receives incoming Twilio webhooks, verifies identity, and initiates the graph.
2. **Supervisor Agent:** A fast classifier that evaluates message intent and routes the state object to the correct domain sub-graph (e.g., `fitness_subgraph`, `finance_subgraph`).
3. **Specialized Sub-Graphs:** Each domain (MVP: Fitness) contains specific agents (Parser, Modeler, Analytics, Coach) with dedicated Pydantic schemas for structured extraction.

## Folder Structure
```text
├── feature_specs/    # Feature specifications and PRD reference (Markdown)
├── src/
│   ├── api/          # FastAPI routers and Twilio webhooks
│   ├── agents/       # LangGraph Supervisor, sub-graphs, and state definitions
│   ├── tools/        # @tool decorated Python functions (DB queries, etc.)
│   ├── core/         # Configuration, logging, security
│   ├── models/       # Pydantic v2 schemas for domain-specific LLM extraction
│   ├── database/     # DB models and Alembic migrations
│   └── services/     # Business logic, onboarding handoffs
├── tests/            # Pytest suites mirroring src/
├── pyproject.toml    
└── CLAUDE.md