"""
Interactive conversation demo with the VAPI voice agent.
This demonstrates how to have a conversation with the agent.
"""
import logging
from src.config_loader import load_config
from src.agent import VAPIVoiceAgent
from src.agent_logic import AgentLogic

logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)


def demo_conversation():
    """Demo conversation with the VAPI voice agent."""
    try:
        # Load configuration
        config = load_config()
        
        # Initialize agent and logic
        agent = VAPIVoiceAgent(config)
        agent_logic = AgentLogic(agent, config)
        
        print("=" * 60)
        print("VAPI Voice Agent - Conversation Demo")
        print("=" * 60)
        print("\nThe agent is ready! Let's have a conversation...\n")
        print("(Type 'quit' or 'exit' to end the conversation)\n")
        
        # Sample conversation
        conversation_messages = [
            "Hello",
            "I need help with my account",
            "Can you check my order status?",
            "Thank you, goodbye"
        ]
        
        print("Sample conversation:\n")
        for user_message in conversation_messages:
            print(f"👤 User: {user_message}")
            
            # Process the message
            response = agent_logic.process_user_message(user_message)
            
            print(f"🤖 Assistant: {response.get('message', '')}")
            print(f"   State: {response.get('state', 'unknown')}\n")
        
        print("=" * 60)
        print("Conversation completed!")
        print("=" * 60)
        
        # Show conversation history
        print("\nConversation History:")
        history = agent_logic.flow_manager.get_conversation_history()
        for entry in history:
            role_icon = "👤" if entry['role'] == 'user' else "🤖"
            print(f"{role_icon} {entry['role'].title()}: {entry['content']}")
        
        # Close agent
        agent.close()
        
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        raise


def interactive_conversation():
    """Interactive conversation - type messages to chat with the agent."""
    try:
        # Load configuration
        config = load_config()
        
        # Initialize agent and logic
        agent = VAPIVoiceAgent(config)
        agent_logic = AgentLogic(agent, config)
        
        print("=" * 60)
        print("VAPI Voice Agent - Interactive Conversation")
        print("=" * 60)
        print("\nType your messages to chat with the agent.")
        print("(Type 'quit' or 'exit' to end)\n")
        
        while True:
            try:
                # Get user input
                user_input = input("👤 You: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("\n👋 Goodbye!")
                    break
                
                # Process the message
                response = agent_logic.process_user_message(user_input)
                
                print(f"🤖 Assistant: {response.get('message', '')}")
                print(f"   State: {response.get('state', 'unknown')}\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}\n")
        
        # Close agent
        agent.close()
        
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    import sys
    
    # Run demo conversation by default
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_conversation()
    else:
        demo_conversation()
