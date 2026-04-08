import asyncio
import os
import sys

# Add current directory to path so we can import GravityDownPy
sys.path.append(os.getcwd())

from GravityDownPy.agent import DownloaderAgent

async def test_gravity():
    print("--- GravityDownPy Core Functional Test ---")
    
    # Initialize agent with brain_enabled=False because Redis is not running
    agent = DownloaderAgent(brain_enabled=False)
    
    # Test with a public video found online (e.g., a simple YouTube link or a direct sample)
    # Using the same test URL from the agent's __main__ block
    urls = ["https://www.youtube.com/watch?v=dQw4w9WgXcQ"]
    
    print(f"Executing task for: {urls}")
    success = await agent.execute_task(urls, output_dir='test_downloads')
    
    if success:
        print("\n[SUCCESS] GravityDownPy successfully resolved and downloaded the media.")
    else:
        print("\n[FAILED] GravityDownPy failed to process the task.")

if __name__ == "__main__":
    asyncio.run(test_gravity())
