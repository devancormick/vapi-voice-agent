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
    
    def list_assistants(self) -> List[Dict[str, Any]]:
        """
        List all assistants.
        
        Returns:
            List of assistant objects
        """
        try:
            response = self.client.get("/assistant")
            response.raise_for_status()
            result = response.json()
            logger.info(f"Retrieved {len(result)} assistants")
            return result if isinstance(result, list) else [result]
        except httpx.HTTPError as e:
            logger.error(f"Failed to list assistants: {e}")
            raise
    
    def get_assistant(self, assistant_id: str) -> Dict[str, Any]:
        """
        Get a specific assistant by ID.
        
        Args:
            assistant_id: ID of the assistant
            
        Returns:
            Assistant object
        """
        try:
            response = self.client.get(f"/assistant/{assistant_id}")
            response.raise_for_status()
            result = response.json()
            logger.info(f"Retrieved assistant: {assistant_id}")
            return result
        except httpx.HTTPError as e:
            logger.error(f"Failed to get assistant: {e}")
            raise
    
    def update_assistant(self, assistant_id: str, assistant_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update an assistant.
        
        Args:
            assistant_id: ID of the assistant to update
            assistant_data: Updated assistant configuration
            
        Returns:
            Updated assistant object
        """
        try:
            response = self.client.put(f"/assistant/{assistant_id}", json=assistant_data)
            response.raise_for_status()
            result = response.json()
            logger.info(f"Assistant updated: {assistant_id}")
            return result
        except httpx.HTTPError as e:
            logger.error(f"Failed to update assistant: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Error response: {e.response.text}")
            raise
    
    def delete_assistant(self, assistant_id: str) -> bool:
        """
        Delete an assistant.
        
        Args:
            assistant_id: ID of the assistant to delete
            
        Returns:
            True if deletion was successful
        """
        try:
            response = self.client.delete(f"/assistant/{assistant_id}")
            response.raise_for_status()
            logger.info(f"Assistant deleted: {assistant_id}")
            return True
        except httpx.HTTPError as e:
            logger.error(f"Failed to delete assistant: {e}")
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
    
    def list_calls(self) -> List[Dict[str, Any]]:
        """
        List all calls.
        
        Returns:
            List of call objects
        """
        try:
            response = self.client.get("/call")
            response.raise_for_status()
            result = response.json()
            return result if isinstance(result, list) else [result]
        except httpx.HTTPError as e:
            logger.error(f"Failed to list calls: {e}")
            raise
    
    def list_phone_numbers(self) -> List[Dict[str, Any]]:
        """
        List all phone numbers.
        
        Returns:
            List of phone number objects
        """
        try:
            response = self.client.get("/phone-number")
            response.raise_for_status()
            result = response.json()
            logger.info(f"Retrieved {len(result)} phone numbers")
            return result if isinstance(result, list) else [result]
        except httpx.HTTPError as e:
            logger.error(f"Failed to list phone numbers: {e}")
            raise
    
    def get_phone_number(self, phone_number_id: str) -> Dict[str, Any]:
        """
        Get a specific phone number by ID.
        
        Args:
            phone_number_id: ID of the phone number
            
        Returns:
            Phone number object
        """
        try:
            response = self.client.get(f"/phone-number/{phone_number_id}")
            response.raise_for_status()
            result = response.json()
            logger.info(f"Retrieved phone number: {phone_number_id}")
            return result
        except httpx.HTTPError as e:
            logger.error(f"Failed to get phone number: {e}")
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
