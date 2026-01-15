# VAPI Voice Agent API Documentation

## Overview

The VAPI Voice Agent provides a Python interface for creating and managing voice-based AI agents using the VAPI platform.

## Configuration

### Environment Variables

- `VAPI_API_KEY`: Your VAPI API key (required)
- `VAPI_API_URL`: VAPI API URL (default: https://api.vapi.ai)

### Configuration Files

Configuration is managed through the `config/agent_config.py` module using Pydantic models:

- `VAPIConfig`: API configuration
- `STTConfig`: Speech-to-Text configuration
- `TTSConfig`: Text-to-Speech configuration
- `AgentConfig`: Agent behavior configuration
- `FlowConfig`: Conversation flow configuration

## Core Classes

### VAPIVoiceAgent

Main agent class for interacting with the VAPI API.

```python
from src.config_loader import load_config
from src.agent import VAPIVoiceAgent

config = load_config()
agent = VAPIVoiceAgent(config)

# Create an assistant
assistant = agent.create_assistant()

# Create a phone call
call = agent.create_phone_call(assistant_id=assistant['id'], phone_number="+1234567890")

# Get call status
status = agent.get_call_status(call_id=call['id'])
```

### AgentLogic

Manages conversation logic and flow.

```python
from src.agent_logic import AgentLogic

agent_logic = AgentLogic(agent, config)

# Process a user message
response = agent_logic.process_user_message("Hello, how are you?")

# Reset conversation
agent_logic.reset_conversation()
```

### FlowManager

Manages conversation flow and state transitions.

```python
from src.flow_manager import FlowManager

flow_manager = FlowManager(initial_state="greeting")

# Get current state prompt
prompt = flow_manager.get_state_prompt()

# Transition to new state
flow_manager.transition_to("listening")

# Add to conversation history
flow_manager.add_to_history("user", "Hello")
```

### PromptManager

Manages system prompts and conversation prompts.

```python
from src.prompts import PromptManager

prompt_manager = PromptManager(base_system_prompt="You are a helpful assistant.")

# Get system prompt
system_prompt = prompt_manager.get_system_prompt()

# Add context
prompt_manager.add_context("User prefers brief responses")

# Build conversation prompt
conversation_prompt = prompt_manager.build_conversation_prompt(flow_manager, "Hello")
```

## Methods

### VAPIVoiceAgent Methods

#### Assistant Operations
- `create_assistant(assistant_data=None)`: Create a VAPI assistant
- `list_assistants()`: List all assistants
- `get_assistant(assistant_id)`: Get assistant details
- `update_assistant(assistant_id, assistant_data)`: Update an assistant
- `delete_assistant(assistant_id)`: Delete an assistant

#### Phone Number Operations
- `list_phone_numbers()`: List all phone numbers
- `get_phone_number(phone_number_id)`: Get phone number details

#### Call Operations
- `create_phone_call(assistant_id, phone_number_id)`: Create a phone call
- `get_call_status(call_id)`: Get call status
- `list_calls()`: List all calls

#### Utility Methods
- `update_conversation_context(role, content)`: Update conversation context
- `clear_conversation_context()`: Clear conversation context
- `close()`: Close the HTTP client

### AgentLogic Methods

- `process_user_message(user_message)`: Process a user message and generate response
- `reset_conversation()`: Reset conversation state and history

### FlowManager Methods

- `get_state_prompt(state=None)`: Get prompt for a state
- `transition_to(new_state)`: Transition to a new state
- `add_to_history(role, content)`: Add entry to conversation history
- `get_conversation_history()`: Get conversation history
- `clear_history()`: Clear conversation history
- `configure_state(state, prompt, transitions, actions)`: Configure a state

### PromptManager Methods

- `get_system_prompt(additional_context=None)`: Get complete system prompt
- `add_context(context)`: Add context to system prompt
- `clear_context()`: Clear all context prompts
- `register_template(name, template)`: Register a prompt template
- `get_template(name, **kwargs)`: Get formatted prompt template
- `build_conversation_prompt(flow_manager, user_message)`: Build conversation prompt
