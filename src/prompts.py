"""
Prompt management for the VAPI voice agent.
"""
from typing import Dict, List, Optional
from src.flow_manager import FlowManager


class PromptManager:
    """Manages system prompts and conversation prompts."""
    
    def __init__(self, base_system_prompt: str = "You are a helpful AI assistant."):
        """
        Initialize the prompt manager.
        
        Args:
            base_system_prompt: Base system prompt
        """
        self.base_system_prompt = base_system_prompt
        self.prompt_templates: Dict[str, str] = {}
        self.context_prompts: List[str] = []
    
    def get_system_prompt(self, additional_context: Optional[str] = None) -> str:
        """
        Get the complete system prompt.
        
        Args:
            additional_context: Additional context to include
            
        Returns:
            Complete system prompt
        """
        prompt = self.base_system_prompt
        
        if self.context_prompts:
            prompt += "\n\nContext:\n" + "\n".join(self.context_prompts)
        
        if additional_context:
            prompt += f"\n\n{additional_context}"
        
        return prompt
    
    def add_context(self, context: str):
        """
        Add context to the system prompt.
        
        Args:
            context: Context to add
        """
        self.context_prompts.append(context)
    
    def clear_context(self):
        """Clear all context prompts."""
        self.context_prompts = []
    
    def register_template(self, name: str, template: str):
        """
        Register a prompt template.
        
        Args:
            name: Template name
            template: Template string
        """
        self.prompt_templates[name] = template
    
    def get_template(self, name: str, **kwargs) -> str:
        """
        Get a formatted prompt template.
        
        Args:
            name: Template name
            **kwargs: Template variables
            
        Returns:
            Formatted prompt
        """
        template = self.prompt_templates.get(name, "")
        return template.format(**kwargs)
    
    def build_conversation_prompt(self, flow_manager: FlowManager, user_message: Optional[str] = None) -> str:
        """
        Build a conversation prompt based on current flow state.
        
        Args:
            flow_manager: Flow manager instance
            user_message: Optional user message
            
        Returns:
            Conversation prompt
        """
        state_prompt = flow_manager.get_state_prompt()
        prompt = f"{state_prompt}"
        
        if user_message:
            prompt += f"\n\nUser said: {user_message}"
        
        history = flow_manager.get_conversation_history()
        if history:
            prompt += "\n\nConversation history:"
            for entry in history[-5:]:  # Last 5 entries
                prompt += f"\n{entry['role']}: {entry['content']}"
        
        return prompt
