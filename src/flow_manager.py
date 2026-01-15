"""
Conversation flow management for the VAPI voice agent.
"""
import logging
from typing import Dict, Any, Optional, List
from enum import Enum

logger = logging.getLogger(__name__)


class ConversationState(str, Enum):
    """Conversation states."""
    GREETING = "greeting"
    LISTENING = "listening"
    PROCESSING = "processing"
    RESPONDING = "responding"
    TRANSITION = "transition"
    ENDING = "ending"


class FlowManager:
    """Manages conversational flows and state transitions."""
    
    def __init__(self, initial_state: str = "greeting"):
        """
        Initialize the flow manager.
        
        Args:
            initial_state: Initial conversation state
        """
        self.current_state = initial_state
        self.states: Dict[str, Dict[str, Any]] = {
            "greeting": {
                "prompt": "Greet the user warmly and ask how you can help.",
                "transitions": ["listening"],
                "actions": []
            },
            "listening": {
                "prompt": "Listen carefully to the user's request.",
                "transitions": ["processing"],
                "actions": []
            },
            "processing": {
                "prompt": "Process the user's request and prepare a response.",
                "transitions": ["responding"],
                "actions": []
            },
            "responding": {
                "prompt": "Provide a clear and helpful response.",
                "transitions": ["listening", "ending"],
                "actions": []
            },
            "ending": {
                "prompt": "End the conversation politely.",
                "transitions": [],
                "actions": []
            }
        }
        self.conversation_history: List[Dict[str, str]] = []
    
    def get_state_prompt(self, state: Optional[str] = None) -> str:
        """
        Get the prompt for a specific state.
        
        Args:
            state: State name (defaults to current state)
            
        Returns:
            State prompt
        """
        state_name = state or self.current_state
        return self.states.get(state_name, {}).get("prompt", "")
    
    def transition_to(self, new_state: str) -> bool:
        """
        Transition to a new state if valid.
        
        Args:
            new_state: Target state
            
        Returns:
            True if transition was successful, False otherwise
        """
        if new_state not in self.states:
            logger.warning(f"Invalid state: {new_state}")
            return False
        
        valid_transitions = self.states.get(self.current_state, {}).get("transitions", [])
        if new_state not in valid_transitions and new_state != self.current_state:
            logger.warning(f"Cannot transition from {self.current_state} to {new_state}")
            return False
        
        self.current_state = new_state
        logger.info(f"Transitioned to state: {new_state}")
        return True
    
    def add_to_history(self, role: str, content: str):
        """
        Add an entry to conversation history.
        
        Args:
            role: Role of the speaker ('user' or 'assistant')
            content: Content of the message
        """
        self.conversation_history.append({"role": role, "content": content})
    
    def get_conversation_history(self) -> List[Dict[str, str]]:
        """
        Get conversation history.
        
        Returns:
            List of conversation entries
        """
        return self.conversation_history.copy()
    
    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []
    
    def configure_state(self, state: str, prompt: str, transitions: List[str], actions: List[str] = None):
        """
        Configure a conversation state.
        
        Args:
            state: State name
            prompt: Prompt for this state
            transitions: List of valid next states
            actions: Optional list of actions for this state
        """
        self.states[state] = {
            "prompt": prompt,
            "transitions": transitions,
            "actions": actions or []
        }
        logger.info(f"Configured state: {state}")
