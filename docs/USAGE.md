# Usage Guide

## Quick Start

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Set up environment variables:**
```bash
cp env.example .env
# Edit .env and add your VAPI_API_KEY
```

3. **Run the agent:**
```bash
python src/main.py
```

## Basic Usage

### Creating an Assistant

```python
from src.config_loader import load_config
from src.agent import VAPIVoiceAgent

# Load configuration
config = load_config()

# Initialize agent
agent = VAPIVoiceAgent(config)

# Create an assistant
assistant = agent.create_assistant()

print(f"Assistant ID: {assistant['id']}")
```

### Creating a Custom Assistant

```python
assistant_data = {
    "name": "Customer Support Agent",
    "firstMessage": "Hello! Thank you for calling customer support.",
    "systemPrompt": "You are a helpful customer support agent. Be professional and courteous.",
    "model": {
        "provider": "openai",
        "model": "gpt-4",
        "temperature": 0.7
    },
    "voice": {
        "provider": "playht",
        "voiceId": "jennifer"
    }
}

assistant = agent.create_assistant(assistant_data)
```

### Processing Messages

```python
from src.agent_logic import AgentLogic

agent_logic = AgentLogic(agent, config)

# Process user messages
response = agent_logic.process_user_message("Hello, I need help with my order")
print(response["message"])

response = agent_logic.process_user_message("Can you check the status?")
print(response["message"])
```

### Managing Conversation Flow

```python
from src.flow_manager import FlowManager

flow_manager = FlowManager()

# Configure custom states
flow_manager.configure_state(
    state="support",
    prompt="Provide technical support assistance.",
    transitions=["listening", "ending"]
)

# Transition between states
flow_manager.transition_to("support")

# Add conversation history
flow_manager.add_to_history("user", "I have a technical issue")
flow_manager.add_to_history("assistant", "I'll help you with that")

# Get conversation history
history = flow_manager.get_conversation_history()
```

### Customizing Prompts

```python
from src.prompts import PromptManager

prompt_manager = PromptManager(
    base_system_prompt="You are a helpful AI assistant specializing in customer service."
)

# Add context
prompt_manager.add_context("Current time: 2024-01-15 10:00 AM")
prompt_manager.add_context("User is a premium customer")

# Get system prompt with context
system_prompt = prompt_manager.get_system_prompt()

# Register and use templates
prompt_manager.register_template(
    "greeting",
    "Hello {name}! Welcome to our service. How can I help you today?"
)

greeting = prompt_manager.get_template("greeting", name="John")
```

## Configuration Examples

### Speech-to-Text Configuration

```python
from config.agent_config import STTConfig

stt_config = STTConfig(
    provider="deepgram",
    model="nova-2",
    language="en",
    smart_format=True
)
```

### Text-to-Speech Configuration

```python
from config.agent_config import TTSConfig

tts_config = TTSConfig(
    provider="playht",
    voice_id="jennifer",
    model="PlayHT2.0",
    speed=1.0
)
```

### Agent Configuration

```python
from config.agent_config import AgentConfig

agent_config = AgentConfig(
    name="Support Agent",
    first_message="Hello! How can I help you?",
    system_prompt="You are a helpful customer support agent.",
    model="gpt-4",
    temperature=0.7,
    max_duration_seconds=600
)
```

## Error Handling

```python
try:
    assistant = agent.create_assistant()
except ValueError as e:
    print(f"Configuration error: {e}")
except httpx.HTTPError as e:
    print(f"API error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## Best Practices

1. **Always handle errors**: Wrap API calls in try-except blocks
2. **Manage conversation context**: Clear context when starting new conversations
3. **Use state management**: Leverage FlowManager for complex conversation flows
4. **Customize prompts**: Tailor system prompts to your use case
5. **Test thoroughly**: Test with various conversation scenarios
6. **Monitor calls**: Use `get_call_status()` to monitor call progress
