import asyncio
import os
import sys

# Add current directory to path
sys.path.append(os.getcwd())

from GravityDownPy.agent import DownloaderAgent

async def test_gravity_instagram():
    print("--- GravityDownPy Instagram Functional Test ---")
    
    # Initialize agent (brain_enabled=False to avoid Redis errors)
    agent = DownloaderAgent(brain_enabled=False)
    
    # Using the Aryan Malik reel provided in the previous turn
    urls = ["https://www.instagram.com/aryan_malik_077/reel/DTF_Zx7kuENcw3_BpPWwURtJzHXEf12llUPysc0/"]
    
    print(f"Executing Instagram task for: {urls}")
    result = await agent.execute_task(urls, output_dir='test_downloads_ig')
    
    if isinstance(result, dict) and result.get("status") == "success":
        print("\n[SUCCESS] GravityDownPy successfully resolved and downloaded the Instagram reel.")
    elif result is True:
        print("\n[SUCCESS] GravityDownPy successfully resolved and downloaded the Instagram reel.")
    else:
        print(f"\n[FAILED] GravityDownPy reported failure: {result}")
        print("This is expected if the session is expired or the account lacks access.")

if __name__ == "__main__":
    asyncio.run(test_gravity_instagram())
