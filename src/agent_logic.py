"""
Agent logic and conversation handling for the VAPI voice agent.
"""
import logging
from typing import Dict, Any, Optional, List
from src.agent import VAPIVoiceAgent
from src.flow_manager import FlowManager, ConversationState
from src.prompts import PromptManager

logger = logging.getLogger(__name__)


class AgentLogic:
    """Manages agent logic and conversation handling."""
    
    def __init__(self, agent: VAPIVoiceAgent, config: Any):
        """
        Initialize the agent logic.
        
        Args:
            agent: VAPIVoiceAgent instance
            config: Agent configuration
        """
        self.agent = agent
        self.config = config
        self.flow_manager = FlowManager(initial_state="greeting")
        self.prompt_manager = PromptManager(base_system_prompt=config.agent.system_prompt)
    
    def process_user_message(self, user_message: str) -> Dict[str, Any]:
        """
        Process a user message and generate a response.
        
        Args:
            user_message: User's message
            
        Returns:
            Response dictionary with message and metadata
        """
        try:
            self.flow_manager.add_to_history("user", user_message)
            
            current_state = self.flow_manager.current_state
            
            if current_state == ConversationState.GREETING:
                response = self._handle_greeting(user_message)
            elif current_state == ConversationState.LISTENING:
                response = self._handle_listening(user_message)
            elif current_state == ConversationState.PROCESSING:
                response = self._handle_processing(user_message)
            elif current_state == ConversationState.RESPONDING:
                response = self._handle_responding(user_message)
            else:
                response = self._handle_default(user_message)
            
            self.flow_manager.add_to_history("assistant", response.get("message", ""))
            self.agent.update_conversation_context("user", user_message)
            self.agent.update_conversation_context("assistant", response.get("message", ""))
            
            return response
        except Exception as e:
            logger.error(f"Error processing user message: {e}")
            return {
                "message": "I apologize, but I encountered an error. Please try again.",
                "error": str(e)
            }
    
    def _handle_greeting(self, user_message: str) -> Dict[str, Any]:
        """Handle greeting state."""
        self.flow_manager.transition_to(ConversationState.LISTENING)
        return {
            "message": "Hello! How can I help you today?",
            "state": ConversationState.LISTENING.value
        }
    
    def _handle_listening(self, user_message: str) -> Dict[str, Any]:
        """Handle listening state."""
        self.flow_manager.transition_to(ConversationState.PROCESSING)
        
        response_message = self._generate_contextual_response(user_message)
        
        self.flow_manager.transition_to(ConversationState.RESPONDING)
        
        return {
            "message": response_message,
            "state": ConversationState.RESPONDING.value
        }
    
    def _handle_processing(self, user_message: str) -> Dict[str, Any]:
        """Handle processing state."""
        response_message = self._generate_contextual_response(user_message)
        self.flow_manager.transition_to(ConversationState.RESPONDING)
        
        return {
            "message": response_message,
            "state": ConversationState.RESPONDING.value
        }
    
    def _handle_responding(self, user_message: str) -> Dict[str, Any]:
        """Handle responding state."""
        if self._should_end_conversation(user_message):
            self.flow_manager.transition_to(ConversationState.ENDING)
            return {
                "message": "Thank you for your time! Have a great day!",
                "state": ConversationState.ENDING.value
            }
        else:
            self.flow_manager.transition_to(ConversationState.LISTENING)
            response_message = self._generate_contextual_response(user_message)
            
            return {
                "message": response_message,
                "state": ConversationState.LISTENING.value
            }
    
    def _handle_default(self, user_message: str) -> Dict[str, Any]:
        """Handle default/unknown state."""
        response_message = self._generate_contextual_response(user_message)
        return {
            "message": response_message,
            "state": self.flow_manager.current_state
        }
    
    def _generate_contextual_response(self, user_message: str) -> str:
        """
        Generate a contextual response based on user message and conversation history.
        
        Args:
            user_message: User's message
            
        Returns:
            Generated response
        """
        conversation_prompt = self.prompt_manager.build_conversation_prompt(
            self.flow_manager,
            user_message
        )
        
        system_prompt = self.prompt_manager.get_system_prompt(
            additional_context=conversation_prompt
        )
        
        return self._process_with_context(user_message, system_prompt)
    
    def _process_with_context(self, user_message: str, system_prompt: str) -> str:
        """
        Process user message with system prompt context.
        
        Args:
            user_message: User's message
            system_prompt: System prompt with context
            
        Returns:
            Generated response
        """
        context = self.agent.conversation_context[-5:] if len(self.agent.conversation_context) > 5 else self.agent.conversation_context
        
        return self._generate_response(user_message, system_prompt, context)
    
    def _generate_response(self, user_message: str, system_prompt: str, context: List[Dict[str, str]]) -> str:
        """
        Generate a response using the configured model.
        
        Args:
            user_message: User's message
            system_prompt: System prompt
            context: Conversation context
            
        Returns:
            Generated response
        """
        return f"I understand you said: {user_message}. How can I assist you further?"
    
    def _should_end_conversation(self, user_message: str) -> bool:
        """
        Determine if conversation should end.
        
        Args:
            user_message: User's message
            
        Returns:
            True if conversation should end
        """
        end_phrases = ["goodbye", "bye", "thanks", "thank you", "done", "finish", "end"]
        user_message_lower = user_message.lower()
        return any(phrase in user_message_lower for phrase in end_phrases)
    
    def reset_conversation(self):
        """Reset conversation state and history."""
        self.flow_manager.clear_history()
        self.flow_manager.current_state = ConversationState.GREETING
        self.agent.clear_conversation_context()
        self.prompt_manager.clear_context()
