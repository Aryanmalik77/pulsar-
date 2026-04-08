import asyncio
from GravityDownPy.agent import DownloaderAgent

async def test_wise_retrieval():
    print("==================================================")
    print("  TEST: Wise Retrieval (Autonomous Visual Pivot)")
    print("==================================================")
    
    agent = DownloaderAgent(brain_enabled=False)
    
    # We use a URL that is known to require login or be private on IG
    # If the user doesn't have a recent valid session, this should trigger the AuthenticationRequiredError in yt-dlp.
    test_urls = ["https://www.instagram.com/reel/DTF_Zx7kuENcw3_BpPWwURtJzHXEf12llUPysc0/"]
    
    print(f"Submitting test url: {test_urls[0]}")
    
    # Execute task should print the striking message, fail, and then pivot to UI Agent
    result = await agent.execute_task(test_urls, run_intel=False)
    
    print("\n--- FINAL RESULT ---")
    print(result)

if __name__ == "__main__":
    asyncio.run(test_wise_retrieval())
