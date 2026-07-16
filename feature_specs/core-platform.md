# Feature Spec: Core Platform & Architecture

## Context for Claude
You are implementing the foundational routing layer of the aiMessage API. This layer must receive inbound webhooks from Twilio, map the phone number to a user ID, and pass the unstructured text into a LangGraph Supervisor node. The Supervisor's sole job is semantic routing—it does not answer the user directly. It outputs a strict JSON decision to route the state object to the correct domain sub-graph (currently just `fitness_subgraph` or `general`). 

Keep the Supervisor LLM prompt lean and use `with_structured_output` to enforce the routing decision.

## Features & User Stories

**1. Native iMessage/SMS Interface**
*   **User Story:** As a competitive bodybuilder, I want to interact with my fitness tracker entirely through standard text messages so that I don't have to navigate a clunky mobile app during my workout.

**2. Pre-filtering Classifier**
*   **User Story:** As a system administrator, I want the system to filter out spam and irrelevant text messages using regex/keywords before hitting the LLM pipeline so that we can minimize unnecessary API compute costs.

**3. Supervisor Routing Agent**
*   **User Story:** As an AI developer, I want a Supervisor Agent to semantically route incoming texts to the appropriate domain sub-graph (e.g., Fitness) so that the system can scale to other lifestyle domains in the future without breaking the core architecture.

## Implementation Guardrails
*   Must use FastAPI `Request` objects to parse inbound Twilio `application/x-www-form-urlencoded` payloads.
*   Must use `async/await` for all operations.
*   Create a Pydantic model for the Supervisor's routing output.