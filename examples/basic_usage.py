"""
Basic usage example for the VAPI voice agent.
"""
import logging
from src.config_loader import load_config
from src.agent import VAPIVoiceAgent
from src.agent_logic import AgentLogic

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """Basic usage example."""
    try:
        # Load configuration
        config = load_config()
        logger.info("Configuration loaded")
        
        # Initialize agent
        agent = VAPIVoiceAgent(config)
        logger.info("Agent initialized")
        
        # Create assistant
        assistant = agent.create_assistant()
        logger.info(f"Assistant created: {assistant.get('id')}")
        
        # Initialize agent logic
        agent_logic = AgentLogic(agent, config)
        logger.info("Agent logic initialized")
        
        # Example: Process some messages
        test_messages = [
            "Hello",
            "I need help with my account",
            "Can you check my balance?",
            "Thank you, goodbye"
        ]
        
        for message in test_messages:
            logger.info(f"User: {message}")
            response = agent_logic.process_user_message(message)
            logger.info(f"Assistant: {response['message']}")
            logger.info(f"State: {response.get('state', 'unknown')}")
        
        # Clean up
        agent.close()
        logger.info("Example completed")
        
    except Exception as e:
        logger.error(f"Error: {e}")
        raise


if __name__ == "__main__":
    main()
