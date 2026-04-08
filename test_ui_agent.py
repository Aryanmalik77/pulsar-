import os
import asyncio
from pulsar_swarm.agents.ui_interaction_agent import UIInteractionAgent

async def test_ui():
    print("--- UI Interaction Agent Dry Run ---")
    
    # Initialize agent
    agent = UIInteractionAgent()
    
    # Define objective (This will trigger the visual loop for login and acquisition)
    objective = "Download this Instagram reel: https://www.instagram.com/aryan_malik_077/reel/DTF_Zx7kuENcw3_BpPWwURtJzHXEf12llUPysc0/. If login is required, handle it autonomously."
    
    # Run task
    print(f"Executing: {objective}")
    result = agent.process_task({"objective": objective})
    
    print("\n[RESULT]")
    print(result)

if __name__ == "__main__":
    try:
        from coding_agent.utils.config import GEMINI_API_KEY
    except ImportError:
        GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "YOUR_API_KEY_HERE")

        
    if not GEMINI_API_KEY:
        print("Error: GEMINI_API_KEY not set.")
    else:
        # Also set it in environ for any sub-calls that check it directly
        os.environ["GEMINI_API_KEY"] = GEMINI_API_KEY
        asyncio.run(test_ui())
