# Feature Spec: Fitness Tracking Sub-Graph (MVP)

## Context for Claude
You are building the core `fitness_subgraph` in LangGraph. This graph receives state from the Supervisor when a user talks about working out. It needs to parse messy, shorthand text ("bench 225x5x3 rpe 8") into strict Pydantic schemas representing the workout. It must also handle querying the database for historical volume and generating coaching insights based on fatigue levels.

Speed is critical. Use efficient prompts and ensure database queries via SQLAlchemy/SQLModel are heavily optimized.

## Features & User Stories

**1. Natural Language Workout Logging**
*   **User Story:** As a competitive bodybuilder, I want to text my workout data in shorthand so that I can log my sets, reps, weight, and effort quickly and without mental resistance.

**2. Exercise Alias Normalization**
*   **User Story:** As a user logging workouts on the fly, I want the system to automatically map my slang or abbreviations (e.g., "db curl") to canonical database movements so that my analytics stay perfectly structured and accurate.

**3. Historical Analytics & Retrieval**
*   **User Story:** As a competitive bodybuilder preparing for a show, I want to ask open-ended questions about my past performance so that I can track my progressive overload and calculate my weekly volume trends.

**4. Proactive Coaching & Auto-Regulation**
*   **User Story:** As an athlete managing fatigue, I want the system to understand when I express feeling tired or overworked so that it can provide real-time, actionable recommendations to drop volume or intensity.

**5. Confirmation Summaries**
*   **User Story:** As a user logging my sets, I want to receive a concise, immediate text response confirming my data was saved so that I have peace of mind that my workout history is safely recorded.

## Implementation Guardrails
*   Define a strict Pydantic schema for `WorkoutLog` containing `exercise_name`, `sets`, `reps`, `weight`, and `rpe`.
*   Ensure the AI agent does not hallucinate exercise data—if the user omits a critical field (like weight), the graph must route to a state that asks the user for clarification.