# Multi-Agent RPG Simulator (Agentic City Simulation)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This project simulates a small town square where multiple AI agents interact with each other autonomously. Each agent is given a unique persona (e.g., a grumpy baker, an overly suspicious town guard). An orchestrator manages the turn-based conversation, passing the global transcript to each agent so they can react organically to one another.

## Features
- **Persona-Driven Agents:** Each AI has a distinct system prompt guiding its behavior.
- **Turn-Based Orchestration:** A central loop manages the conversation order.
- **Shared Memory:** Agents read from a shared global transcript to understand context.
- **Safety Limits:** A hardcoded turn limit prevents runaway API costs.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the simulator to watch the agents interact:
```bash
python src/city_simulator.py --rounds 3
```
