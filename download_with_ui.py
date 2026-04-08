import os
os.environ['GEMINI_API_KEY'] = 'AIzaSyCIowcDdDNFOrsfnFP442KSYKJWal3iJb0'

from pulsar_swarm.agents.ui_interaction_agent import UIInteractionAgent
from pulsar_swarm.tools.gravity_tool import gravity_download

def main():
    url = "https://www.instagram.com/aryan_malik_077/reel/DTF_Zx7kuENcw3_BpPWwURtJzHXEf12llUPysc0/?hl=en"
    
    print("Initializing UIInteractionAgent with Gemini API Key...")
    agent = UIInteractionAgent()
    
    print("\n--- STEP 1: UI Agent visual login sequence ---")
    mission = {
        "objective": "Login to Instagram"
    }
    result_auth = agent.process_task(mission)
    print(f"Auth Mission Output: {result_auth}")
    
    print("\n--- STEP 2: Downloading via Video Downloader ---")
    result_dl = gravity_download(url)
    print(f"Download Output: {result_dl}")
    
if __name__ == "__main__":
    main()
