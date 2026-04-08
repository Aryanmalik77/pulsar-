import os
import sys
import time
import subprocess
from pulsar_swarm.agents.ui_interaction_agent import UIInteractionAgent

def launch_browser(url):
    """Launches Chrome with a specific URL."""
    print(f"[VisualRecovery] Launching Chrome to {url}...")
    try:
        # Use start command on Windows to launch default browser or chrome
        subprocess.Popen(['start', 'chrome', url], shell=True)
        time.sleep(5) # Wait for page to load
    except Exception as e:
        print(f"[VisualRecovery] Browser launch failed: {e}")

def main():
    # URL provided by the user (Cleaned format)
    reel_url = "https://www.instagram.com/aryan_malik_077/reel/DTF_Zx7kuENcw3_BpPWwURtJzHXEf12llUPysc0/"
    downloader_url = "https://snapinsta.app"
    
    # 1. Launch Browser to Downloader
    launch_browser(downloader_url)
    
    # 2. Initialize UI Interaction Agent
    agent = UIInteractionAgent()
    
    # 3. Define visual mission (Refined prompt)
    mission = {
        "objective": f"Use the browser page at snapinsta.app to download this Instagram Reel: {reel_url}. Step 1: Paste the link into the white input box. Step 2: Click 'Download'. Step 3: Wait for processing, then click the green 'Download Video' button.",
        "max_steps": 25 # Increased for higher success rate
    }
    
    print(f"--- PULSAR SWARM: VISUAL MISSION START ---")
    print(f"Goal: {mission['objective']}")
    
    # Process Task
    result = agent.process_task(mission)
    
    print("\n" + "="*50)
    print("VISUAL MISSION COMPLETE")
    print("="*50)
    print(f"Status: {result.get('status')}")
    print(f"Message: {result.get('message')}")
    print("="*50)

if __name__ == "__main__":
    main()
