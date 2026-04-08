import os
import sys
from pulsar_swarm.agents.ui_interaction_agent import UIInteractionAgent

def main():
    # Second URL provided by the user (Public)
    reel_url = "https://www.instagram.com/reel/DWlv1L_jwUY/?utm_source=ig_web_copy_link&igsh=NTc4MTIwNjQ2YQ=="
    
    # Initialize UI Interaction Agent
    agent = UIInteractionAgent()
    
    # Define mission (Programmatic first as it was detected as public)
    mission = {
        "objective": f"Download Instagram Reel: {reel_url}",
        "max_steps": 10
    }
    
    print(f"--- PULSAR SWARM: MISSION V2 START ---")
    print(f"Goal: {mission['objective']}")
    
    # Ensure GEMINI_API_KEY is available
    if not os.getenv("GEMINI_API_KEY"):
        print("[WARN] GEMINI_API_KEY not found in environment.")

    # Process Task
    # Since the objective doesn't have "snapinsta" or "browser", 
    # the refined UIInteractionAgent will route to GravityTool.
    result = agent.process_task(mission)
    
    print("\n" + "="*50)
    print("MISSION V2 COMPLETE")
    print("="*50)
    print(f"Status: {result.get('status')}")
    print(f"Message: {result.get('message')}")
    print("="*50)

if __name__ == "__main__":
    main()
