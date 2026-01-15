# VAPI Voice Agent

A functional AI voice agent built with VAPI (Voice AI Platform) that handles natural, human-like conversations based on predefined logic and prompts.

## Features

- Natural voice conversations using VAPI
- Configurable conversational flows and prompts
- Speech-to-text and text-to-speech integration
- Context-aware interactions
- Flexible agent logic configuration

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your VAPI API key
```

3. Configure the agent in `config/agent_config.py`

4. Run the agent:
```bash
python src/main.py
```

## Configuration

See `config/agent_config.py` for agent configuration options.

## Documentation

See `docs/` directory for detailed documentation.
