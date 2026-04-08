import os
import sys

# Add current directory to sys.path
sys.path.append(os.getcwd())

# Ensure API Key is present (even if mock)
if not os.getenv("GEMINI_API_KEY"):
    os.environ["GEMINI_API_KEY"] = "MOCK_KEY"

from pulsar_swarm.orchestrator import PulsarSwarmOrchestrator
from pulsar_swarm.daily_ops import DailyOperationsRunner

def demo():
    print("--- PULSAR SWARM: FULL DAY DEMO ---")
    
    # Initialize 16-agent hub + 9-layer engine
    orch = PulsarSwarmOrchestrator()
    
    # Initialize Daily Runner
    runner = DailyOperationsRunner(orch)
    
    # 1. Morning Boot
    runner.run_morning_boot()
    
    # 2. Active Operations (with a signal)
    runner.run_active_operations("Sustainable Maritime Biofuel Startup")
    
    # 3. Evening Consolidation
    runner.run_evening_consolidation()
    
    print("\n--- DEMO COMPLETE ---")

if __name__ == "__main__":
    demo()
