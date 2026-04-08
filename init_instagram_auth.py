import os
from pulsar_swarm.agents.ui_interaction_agent import UIInteractionAgent

def main():
    print("--- PULSAR SWARM: AUTH INITIALIZATION ---")
    print("Step 1: Launching Headed Browser for Instagram Login...")
    
    # We use UIInteractionAgent to trigger the login mission
    agent = UIInteractionAgent()
    
    # The mission objective matches our new intent filter
    mission = {
        "objective": "Log in to Instagram to enable private reel downloads.",
    }
    
    # agent.process_task is sync and handles its own loops, so we call it directly
    # This avoids the "Cannot run the event loop while another loop is running" error.
    result = agent.process_task(mission)
    
    print("\n" + "="*50)
    print("AUTH INITIALIZATION COMPLETE")
    print("="*50)
    print(f"Status: {result.get('status')}")
    print(f"Message: {result.get('message')}")
    print("="*50)
    print("\nNow you can download private reels directly via GravityDownPy!")

if __name__ == "__main__":
    main()
