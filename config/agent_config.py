"""
Configuration for the VAPI voice agent.
"""
from pydantic import BaseModel
from typing import Optional, Dict, List, Any


class VAPIConfig(BaseModel):
    """VAPI API configuration."""
    api_key: str
    api_url: str = "https://api.vapi.ai"
    timeout: int = 30


class STTConfig(BaseModel):
    """Speech-to-Text configuration."""
    provider: str = "deepgram"
    model: str = "nova-2"
    language: str = "en"
    smart_format: bool = True
    encoding: str = "linear16"
    sample_rate: int = 16000


class TTSConfig(BaseModel):
    """Text-to-Speech configuration."""
    provider: str = "playht"
    voice_id: str = "jennifer"
    model: str = "PlayHT2.0"
    speed: float = 1.0
    temperature: float = 0.8


class AgentConfig(BaseModel):
    """Main agent configuration."""
    name: str = "AI Voice Agent"
    first_message: str = "Hello! How can I help you today?"
    system_prompt: str = "You are a helpful AI assistant. Be natural, friendly, and context-aware in your responses."
    model: str = "gpt-3.5-turbo"
    temperature: float = 0.7
    max_duration_seconds: int = 600
    end_call_function: Optional[str] = None
    enable_recording: bool = False


class FlowConfig(BaseModel):
    """Conversation flow configuration."""
    initial_state: str = "greeting"
    states: Dict[str, Dict[str, Any]] = {}
    transitions: Dict[str, List[str]] = {}


class VoiceAgentConfig(BaseModel):
    """Complete voice agent configuration."""
    vapi: VAPIConfig
    stt: STTConfig = STTConfig()
    tts: TTSConfig = TTSConfig()
    agent: AgentConfig = AgentConfig()
    flow: FlowConfig = FlowConfig()
