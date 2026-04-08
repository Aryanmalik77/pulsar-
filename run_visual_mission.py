import os
import sys
import time

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))

from pulsar_swarm.orchestrator import PulsarSwarmOrchestrator

def run_final_visual_mission():
    print("\n" + "=" * 80)
    print("  PULSAR SWARM: FINAL VISUAL AUTONOMY MISSION (BETA)")
    print("=" * 80)
    
    # 1. Environment Ready
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        # Fallback to config.py key if not in environment
        from pulsar_swarm.ui_interaction.utils.config import GEMINI_API_KEY
        os.environ["GEMINI_API_KEY"] = GEMINI_API_KEY
        print(f"[PRE-FLIGHT] Using API Key from config.py: {GEMINI_API_KEY[:10]}...")

    # 2. Initialize Pulsar Orchestrator
    print(f"\n[Boot] Initializing Pulsar Swarm Orchestrator...")
    try:
        orch = PulsarSwarmOrchestrator()
    except Exception as e:
        print(f"FAILED to initialize orchestrator: {e}")
        return

    # 3. Dispatch Visual Signal
    # This involves a transition from Cognitive consensus to Physical UI action.
    signal = "Perform a secure login to Instagram and verify account status."
    
    print(f"\n[MISSION START] Signal: {signal}")
    print("[WARNING] A headed browser window (Chrome/Edge) will launch shortly.")
    
    start_time = time.time()
    try:
        # run_full_pipeline will handle Phases 1-3, then Phase 4 will trigger UIInteractionAgent
        verdict = orch.run_full_pipeline(signal)
        end_time = time.time()
        
        # 4. Mission Verdict Analysis
        print("\n" + "=" * 50)
        print("  VISUAL MISSION VERDICT")
        print("=" * 50)
        print(f"Elapsed Time: {end_time - start_time:.2f}s")
        print(f"Status: {verdict.get('status', 'FAILED')}")
        print(f"Verdict: {verdict.get('verdict', 'N/A')}")
        print(f"Agent Involved: {verdict.get('agent', 'Unknown')}")
        
        # 5. Verify Graph Status
        stats = orch.memory.get_graph_stats()
        print(f"\n[SentientGraph] Total Nodes: {stats['total_nodes']}")
        
        if verdict.get('status') == 'success':
            print("\n[SUCCESS] Pulsar Swarm has achieved Full Visual Autonomy.")
        else:
            print("\n[WARNING] Mission reached verdict but may require manual HITL intervention.")
            
    except Exception as e:
        print(f"CRITICAL FAILURE during visual mission: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    run_final_visual_mission()
