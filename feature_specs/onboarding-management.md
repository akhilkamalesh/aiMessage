# Feature Spec: Onboarding & Account Management

## Context for Claude
You are building the bridge between the web frontend and the SMS backend. When a user creates an account on the web, they need a frictionless way to link their phone number to their new database profile. We are doing this via a deep-link SMS handshake. You will need to implement the database models for User profiles and the webhook logic that handles verification tokens.

## Features & User Stories

**1. Web-Based Onboarding Portal**
*   **User Story:** As a new user, I want to create an account and input my baseline metrics (e.g., units, current split) via a standard web form so that I don't have to type complex setup parameters on my phone.

**2. Automated Number Provisioning**
*   **User Story:** As a platform user, I want to be assigned a dedicated virtual phone number immediately upon account creation so that I have a reliable, permanent contact to text my data to.

**3. Deep-Link SMS Handshake**
*   **User Story:** As a new user finishing web setup, I want to click a button that opens a pre-filled text message on my phone so that I can instantly verify my device and link my iMessage to my profile.

**4. Passwordless Authentication**
*   **User Story:** As an active user, I want the system to authenticate me automatically based on my incoming phone number so that I never have to log in or remember a password when tracking my workouts.

**5. Fallback Registration Routing**
*   **User Story:** As a system administrator, I want unrecognized phone numbers to receive an automated text with a registration link so that we can capture new users and prevent unauthorized access to the LLM pipeline.

## Implementation Guardrails
*   Create a `User` schema in SQLAlchemy/SQLModel that stores the verified phone number.
*   The Twilio webhook must intercept all incoming messages, check the `From` number against the database. If it does not exist, immediately return a registration link without invoking LangGraph.