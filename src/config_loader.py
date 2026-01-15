"""
Configuration loader for the VAPI voice agent.
"""
import os
from typing import Optional
from dotenv import load_dotenv
from config.agent_config import VoiceAgentConfig, VAPIConfig, STTConfig, TTSConfig, AgentConfig, FlowConfig


def load_config() -> VoiceAgentConfig:
    """
    Load configuration from environment variables.
    
    Returns:
        VoiceAgentConfig: Complete configuration object
    """
    load_dotenv()
    
    api_key = os.getenv("VAPI_API_KEY")
    if not api_key:
        raise ValueError("VAPI_API_KEY environment variable is required")
    
    api_url = os.getenv("VAPI_API_URL", "https://api.vapi.ai")
    
    vapi_config = VAPIConfig(
        api_key=api_key,
        api_url=api_url
    )
    
    stt_config = STTConfig()
    tts_config = TTSConfig()
    agent_config = AgentConfig()
    flow_config = FlowConfig()
    
    return VoiceAgentConfig(
        vapi=vapi_config,
        stt=stt_config,
        tts=tts_config,
        agent=agent_config,
        flow=flow_config
    )
