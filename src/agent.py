"""
Core VAPI voice agent implementation.
"""
import logging
from typing import Optional, Dict, Any, List
import httpx
from config.agent_config import VoiceAgentConfig

logger = logging.getLogger(__name__)


class VAPIVoiceAgent:
    """Main VAPI voice agent class."""
    
    def __init__(self, config: VoiceAgentConfig):
        """
        Initialize the VAPI voice agent.
        
        Args:
            config: Voice agent configuration
        """
        self.config = config
        self.client = httpx.Client(
            base_url=config.vapi.api_url,
            headers={
                "Authorization": f"Bearer {config.vapi.api_key}",
                "Content-Type": "application/json"
            },
            timeout=config.vapi.timeout
        )
        self.conversation_context: List[Dict[str, str]] = []
    
    def create_assistant(self, assistant_data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Create a VAPI assistant.
        
        Args:
            assistant_data: Custom assistant configuration (optional)
            
        Returns:
            Assistant creation response
        """
        if assistant_data is None:
            assistant_data = self._build_default_assistant_config()
        
        try:
            response = self.client.post("/assistant", json=assistant_data)
            response.raise_for_status()
            result = response.json()
            logger.info(f"Assistant created successfully: {result.get('id')}")
            return result
        except httpx.HTTPError as e:
            logger.error(f"Failed to create assistant: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Error response: {e.response.text}")
            raise
    
    def _build_default_assistant_config(self) -> Dict[str, Any]:
        """Build default assistant configuration from config."""
        config = {
            "model": {
                "provider": "openai",
                "model": self.config.agent.model,
                "messages": [
                    {
                        "role": "system",
                        "content": self.config.agent.system_prompt
                    }
                ]
            },
            "voice": {
                "provider": "vapi",
                "voiceId": self.config.tts.voice_id
            },
            "transcriber": {
                "provider": self.config.stt.provider,
                "model": self.config.stt.model
            }
        }
        
        # Add optional fields if configured
        if self.config.agent.name:
            config["name"] = self.config.agent.name
        
        if self.config.agent.enable_recording:
            config["recordingEnabled"] = True
            
        return config
    
    def create_phone_call(self, assistant_id: str, phone_number: str) -> Dict[str, Any]:
        """
        Create a phone call using the assistant.
        
        Args:
            assistant_id: ID of the assistant to use
            phone_number: Phone number to call
            
        Returns:
            Call creation response
        """
        call_data = {
            "assistantId": assistant_id,
            "phoneNumberId": phone_number
        }
        
        try:
            response = self.client.post("/call", json=call_data)
            response.raise_for_status()
            result = response.json()
            logger.info(f"Call created: {result.get('id')}")
            return result
        except httpx.HTTPError as e:
            logger.error(f"Failed to create call: {e}")
            raise
    
    def get_call_status(self, call_id: str) -> Dict[str, Any]:
        """
        Get status of a phone call.
        
        Args:
            call_id: ID of the call
            
        Returns:
            Call status information
        """
        try:
            response = self.client.get(f"/call/{call_id}")
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            logger.error(f"Failed to get call status: {e}")
            raise
    
    def update_conversation_context(self, role: str, content: str):
        """
        Update conversation context for context-aware responses.
        
        Args:
            role: Role of the speaker ('user' or 'assistant')
            content: Content of the message
        """
        self.conversation_context.append({"role": role, "content": content})
    
    def clear_conversation_context(self):
        """Clear conversation context."""
        self.conversation_context = []
    
    def close(self):
        """Close the HTTP client."""
        self.client.close()
