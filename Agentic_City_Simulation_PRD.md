# Product Requirements Document (PRD)

**Project Title:** Multi-Agent RPG Simulator (Agentic City Simulation)
**Category:** Python - AI Agents & Orchestration
**Target Audience:** Researchers, Game Developers.

## 1. Executive Summary & Objective
The Agentic City Simulation sets up a virtual text-based environment where multiple AI agents, each with a distinct persona (e.g., a Baker, a Guard), interact with one another autonomously. The system orchestrates a turn-based conversation, passing the context history to each agent so they can react to what the others just said or did.

## 2. Core Features & Capabilities
- **Persona Initialization:** Agents are instantiated with specific system prompts defining their role, personality, and current goal.
- **Turn-Based Orchestration:** A central loop manages speaking order and maintains a global transcript.
- **Autonomous Interaction:** Agents generate their responses based on the global transcript, allowing organic conversations and conflicts to emerge.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`

### 3.1 Required Directory Structure
```text
Agentic_City_Simulation/
├── Agentic_City_Simulation_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── city_simulator.py
└── tests/
    └── test_city_simulator.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** AI Research / Generative Agents.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Multi-Agent RPG Simulator`.
  - **Commit 2:** Message: `Add Agent class with distinct personas`.
  - **Commit 3:** Message: `Implement orchestration loop for agent interaction`.

## 5. Security & Edge Cases
- **Infinite Conversations:** If left unchecked, the agents will talk forever, consuming API credits. The simulation must have a strict `MAX_ROUNDS` limit enforced by the orchestrator.
