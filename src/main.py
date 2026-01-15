"""
Main entry point for the VAPI voice agent.
"""
import logging
import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.config_loader import load_config
from src.agent import VAPIVoiceAgent
from src.agent_logic import AgentLogic

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Main function to run the VAPI voice agent."""
    try:
        config = load_config()
        logger.info("Configuration loaded successfully")
        
        agent = VAPIVoiceAgent(config)
        logger.info("VAPI voice agent initialized")
        
        agent_logic = AgentLogic(agent, config)
        logger.info("Agent logic initialized")
        
        assistant = agent.create_assistant()
        logger.info(f"Assistant created with ID: {assistant.get('id')}")
        
        logger.info("VAPI voice agent is ready!")
        logger.info(f"Assistant ID: {assistant.get('id')}")
        logger.info("Use the VAPI API to create calls with this assistant ID")
        
    except Exception as e:
        logger.error(f"Error initializing agent: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
