import os
import sys
import threading
import time

# Ensure project root on path
ROOT = r"C:\Users\HP\Pulsar"
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

# Force HUD Enabled
os.environ["HUD_ENABLED"] = "1"
os.environ["GEMINI_API_KEY"] = "AIzaSyCIowcDdDNFOrsfnFP442KSYKJWal3iJb0"

from pulsar_swarm.agents.ui_interaction_agent import UIInteractionAgent

def main():
    print("="*60)
    print("PULSAR SYSTEM - VISUAL DOWNLOAD MISSION")
    print("="*60)
    
    agent = UIInteractionAgent()
    
    # Mission details
    # We include 'visual' and 'see' to force the UI Agentic Loop (HUD enabled)
    # and provide the credentials explicitly.
    url = "https://www.instagram.com/aryan_malik_077/reel/DTF_Zx7kuENcw3_BpPWwURtJzHXEf12llUPysc0/?hl=en"
    username = "aryan_malik_077"
    password = "Ar@151203"
    
    mission_text = (
        f"Perform a VISUAL download of the Instagram reel: {url}. "
        f"First, open the browser and go to Instagram. "
        f"Login using username '{username}' and password '{password}'. "
        f"Dismiss any popups or 'Save Info' prompts. "
        f"Once logged in, navigate to the reel and use the visual interaction to initiate a download. "
        f"I want to see your HUD active and displaying your intent and progress on screen."
    )
    
    context = {
        "objective": mission_text
    }
    
    print(f"Starting Mission: {mission_text}\n")
    
    # Run the task. This will trigger Case B in UIInteractionAgent.
    result = agent.process_task(context)
    
    print("\n" + "="*60)
    print(f"MISSION RESULT: {result.get('status')}")
    print(f"MESSAGE: {result.get('message', 'No message')}")
    print(f"VERDICT: {result.get('verdict', 'N/A')}")
    print("="*60)

if __name__ == "__main__":
    main()
