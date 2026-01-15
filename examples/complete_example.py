"""
Complete example demonstrating all VAPI voice agent features.
"""
import logging
from src.config_loader import load_config
from src.agent import VAPIVoiceAgent

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """Complete example of VAPI voice agent usage."""
    try:
        # Load configuration
        config = load_config()
        logger.info("Configuration loaded")
        
        # Initialize agent
        agent = VAPIVoiceAgent(config)
        logger.info("Agent initialized")
        
        # List existing assistants
        logger.info("\n=== Listing Assistants ===")
        assistants = agent.list_assistants()
        logger.info(f"Found {len(assistants)} assistants")
        for assistant in assistants[:3]:  # Show first 3
            logger.info(f"  - {assistant.get('name')}: {assistant.get('id')}")
        
        # Create a new assistant
        logger.info("\n=== Creating Assistant ===")
        assistant = agent.create_assistant()
        assistant_id = assistant.get('id')
        logger.info(f"Created assistant: {assistant_id}")
        
        # Get assistant details
        logger.info("\n=== Getting Assistant Details ===")
        assistant_details = agent.get_assistant(assistant_id)
        logger.info(f"Assistant name: {assistant_details.get('name')}")
        logger.info(f"Voice: {assistant_details.get('voice', {}).get('voiceId')}")
        logger.info(f"Model: {assistant_details.get('model', {}).get('model')}")
        
        # List phone numbers
        logger.info("\n=== Listing Phone Numbers ===")
        try:
            phone_numbers = agent.list_phone_numbers()
            logger.info(f"Found {len(phone_numbers)} phone numbers")
            for phone in phone_numbers[:3]:  # Show first 3
                logger.info(f"  - {phone.get('number')}: {phone.get('id')}")
        except Exception as e:
            logger.warning(f"Could not list phone numbers: {e}")
        
        # List calls
        logger.info("\n=== Listing Calls ===")
        try:
            calls = agent.list_calls()
            logger.info(f"Found {len(calls)} calls")
        except Exception as e:
            logger.warning(f"Could not list calls: {e}")
        
        # Clean up - delete the assistant
        logger.info("\n=== Cleanup ===")
        try:
            agent.delete_assistant(assistant_id)
            logger.info(f"Deleted assistant: {assistant_id}")
        except Exception as e:
            logger.warning(f"Could not delete assistant: {e}")
        
        # Close the agent
        agent.close()
        logger.info("\n=== Example completed successfully ===")
        
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    main()
