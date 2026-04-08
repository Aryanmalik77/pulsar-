import asyncio
import os
import sys
import traceback
from google import genai
from google.genai import types

# Add current directory to path to reach config
sys.path.append(os.getcwd())
from pulsar_swarm.ui_interaction.utils import config

async def test_connection():
    api_key = config.GEMINI_API_KEY
    model_name = "models/gemini-2.0-flash-exp" # Let's test the most stable one
    
    print(f"--- Direct Test of {model_name} ---")
    print(f"API Key: {api_key[:10]}...")
    
    client = genai.Client(
        api_key=api_key,
        http_options={'api_version': 'v1alpha'}
    )
    
    live_config = {"response_modalities": ["TEXT"]}
    
    try:
        print(f"Attempting connect to {model_name}...")
        async with client.aio.live.connect(model=model_name, config=live_config) as session:
            print(f"[SUCCESS] Handshake successful with {model_name}!")
            # Send a small text to verify
            await session.send("Hello")
            print("Message sent.")
            async for response in session.receive():
                print(f"Received: {response}")
                break
            return True
    except Exception as e:
        print(f"[ERROR] Connection failed: {e}")
        traceback.print_exc()
        return False

if __name__ == "__main__":
    asyncio.run(test_connection())
