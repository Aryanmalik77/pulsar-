import asyncio
import os
import sys
from google import genai
from google.genai import types

# Add current directory to path to reach config
sys.path.append(os.getcwd())
from pulsar_swarm.ui_interaction.utils import config

async def test_single_model(model_name):
    print(f"--- Testing {model_name} ---")
    client = genai.Client(
        api_key=config.GEMINI_API_KEY,
        http_options={'api_version': 'v1alpha'}
    )
    
    config_live = {"response_modalities": ["TEXT"]}
    
    try:
        print(f"Connecting to {model_name}...")
        async with asyncio.timeout(15):
            async with client.aio.live.connect(model=model_name, config=config_live) as session:
                print(f"[SUCCESS] Connected to {model_name}")
                return True
    except Exception as e:
        print(f"[FAILURE] {model_name}: {e}")
        return False

async def main():
    models = config.GEMINI_LIVE_MODELS
    for m in models:
        await test_single_model(m)

if __name__ == "__main__":
    asyncio.run(main())
