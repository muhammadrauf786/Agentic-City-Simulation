# Agentic City Simulation: Multi-Agent Persona Conversation in Python

A small Python experiment where three persona agents, a grumpy baker, a suspicious town guard, and a street seller, take turns speaking in a shared town square transcript.

Full write-up: https://muhammadrauf.com/multi-agent-simulation-python/

## Scope, read first

This is a conversation loop, not a city simulation engine. There is no map, inventory, money, private memory, tool use, or world state. The transcript is the whole world, every agent reads all of it on every turn, and errors are appended as dialogue. The requirements document asks for a strict maximum rounds limit, but the code enforces none, so treat the rounds argument as a budget decision.

## Cast

- Brom, a grumpy baker protecting secret recipes
- Elara, an overly suspicious town guard looking for spies
- Finn, an enthusiastic street urchin selling magic rocks

## Features

- Persona system prompts with a fixed speaking order
- Shared global transcript for continuity across turns
- One or two sentence replies, capped at 100 output tokens
- Placeholder dialogue when the package or API key is missing

## Installation

```bash
git clone https://github.com/muhammadrauf786/Agentic-City-Simulation.git
cd Agentic-City-Simulation
pip install -r requirements.txt
python src/city_simulator.py --rounds 3
```

Set OPENAI_API_KEY in your environment for real dialogue. Python 3.9 or newer. Start with a small round count and watch cost, because the full transcript is resent on every turn.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists. It checks that the Agent class is present after import. Turn order, transcript growth, missing key behaviour, error handling, and round limits are not covered. Live model dialogue was not verified in the 2026-12-27 check.

## Limitations

- Hardcoded cast, scene, model, and output length, with no configuration file
- Omniscient shared transcript, no private memory, goals, actions, or world state
- No enforced maximum rounds, token budget, timeout, or failure stop
- Missing package, missing key, and model errors are spoken as dialogue and appended to memory
- Model output enters the next prompt without fencing, so prompt injection is not isolated
- Unpinned openai dependency, hardcoded older model, mixed old and new client setup
- Nothing is saved, so scenes vanish when the terminal closes

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). A round cap, a separate error channel, and fake model tests are the highest value first fixes.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
