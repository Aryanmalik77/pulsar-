import os
import sys
from pulsar_swarm.agents.ui_interaction_agent import UIInteractionAgent

def main():
    # URL provided by the user
    reel_url = "https://www.instagram.com/aryan_malik_077/reel/DTF_Zx7kuENcw3_BpPWwURtJzHXEf12llUPysc0/?hl=en"
    
    # Initialize UI Interaction Agent
    agent = UIInteractionAgent()
    
    # Define mission
    mission = {
        "objective": f"Download Instagram Reel: {reel_url}",
        "max_steps": 10
    }
    
    print(f"--- PULSAR SWARM: MISSION START ---")
    print(f"Goal: {mission['objective']}")
    
    # Ensure GEMINI_API_KEY is available (though GravityTool doesn't strictly need it, 
    # UIInteractionAgent might for other thoughts)
    if not os.getenv("GEMINI_API_KEY"):
        print("[WARN] GEMINI_API_KEY not found in environment.")

    # Process Task
    result = agent.process_task(mission)
    
    print("\n" + "="*50)
    print("MISSION COMPLETE")
    print("="*50)
    print(f"Status: {result.get('status')}")
    print(f"Message: {result.get('message')}")
    print("="*50)

if __name__ == "__main__":
    main()
