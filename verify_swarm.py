"""
Verification Script: Swarm Engine Wiring
========================================
Checks if all 16 agents correctly access the 9 intelligence engine layers
through the property-based bindings in BasePulsarAgent.
"""

import sys
import os

# Set PYTHONPATH
sys.path.append(os.getcwd())

# Set dummy key for Pydantic/Client init
os.environ["GEMINI_API_KEY"] = "MOCK_KEY"

from pulsar_swarm.orchestrator import PulsarSwarmOrchestrator
from pulsar_swarm.core.base_agent import BasePulsarAgent

def verify_wiring():
    print("--- Swarm Wiring Verification ---")
    
    # Initialize orchestrator (which registers engines)
    try:
        orch = PulsarSwarmOrchestrator()
    except Exception as e:
        print(f"Orchestrator init failed: {e}")
        sys.exit(1)

    print(f"\nVerifying {len(orch.all_agents)} agents...")
    
    engine_names = [
        "graph", "orchestration", "cognitive", "ethics", 
        "strategic", "pursuit", "maturity_engine", "evolution", "legal"
    ]
    
    success_count = 0
    all_failed = []

    for agent in orch.all_agents:
        print(f"\nChecking {agent.agent_name}:")
        agent_success = True
        for engine in engine_names:
            try:
                # Access the property
                val = getattr(agent, engine)
                if val is None:
                    print(f"  [FAIL] {engine} is None")
                    agent_success = False
                else:
                    # Print class name to verify it's the right object
                    print(f"  [OK] {engine} wired ({val.__class__.__name__})")
            except Exception as e:
                print(f"  [FAIL] {engine} failed: {e}")
                agent_success = False
        
        if agent_success:
            success_count += 1
        else:
            all_failed.append(agent.agent_name)

    print(f"\n--- Result: {success_count}/{len(orch.all_agents)} agents fully wired ---")
    
    if all_failed:
        print(f"Failed agents: {', '.join(all_failed)}")
        sys.exit(1)
    else:
        print("Integration verified successfully.")
        sys.exit(0)

if __name__ == "__main__":
    verify_wiring()
