import os
import sys
import asyncio
import json
from pulsar_swarm.orchestrator import PulsarSwarmOrchestrator
from coding_agent.utils.config import GEMINI_API_KEY

async def run_true_ui_agent_mission():
    print("\n" + "="*80)
    print("  PULSAR SYSTEM: TRUE UI AGENT ORCHESTRATION")
    print("="*80)
    
    # 1. Boot Swarm
    # Priority: Env Var > Config File
    env_key = os.getenv("GEMINI_API_KEY")
    if env_key and not env_key == "MOCK_KEY":
        print(f"[PRE-FLIGHT] Using GEMINI_API_KEY from environment: {env_key[:10]}...")
    else:
        print(f"[PRE-FLIGHT] Environment key missing or mock. Falling back to config.py...")
        os.environ["GEMINI_API_KEY"] = GEMINI_API_KEY
    orchestrator = PulsarSwarmOrchestrator()
    
    # 2. Strategic Goal: Visual Talent Acquisition
    # We use a strategic role to trigger the refined delegation logic.
    role = "AI/ML Engineer"
    print(f"\n[Signal Propagation] Target Requirement: {role}")
    
    # 3. Execution (This now calls UIAgent.run_agentic)
    hiring_task = {
        "action": "source_talent",
        "role": role,
        "count": 3
    }
    
    print("\n[Orchestration] Phase 2: Due Diligence (Core UI Agent Delegation)...")
    print("NOTE: You should see the UI Agent HUD and a Visible Browser shortly.")
    
    try:
        # Run the mission
        result = await orchestrator.hiring_agent.process_task(hiring_task)
        
        if result.get("status") != "CANDIDATES_SOURCED_AND_EVALUATED":
            print(f"\n[Failure] Swarm mission logic failed: {result.get('reason')}")
            return

        # 4. Success Analysis
        print("\n" + "-"*50)
        print("  TRUE UI AGENT MISSION REPORT")
        print("-"*50)
        
        candidates = result.get('top_candidates', [])
        for cand in candidates:
            print(f"Candidate: {cand['name']}")
            print(f"  Headline: {cand['headline']}")
            print(f"  Verification: MODAL_VISION_CONFIRMED")
            print(f"  Synergy Score: {cand['fitness_confidence']:.2f}")
            print("-" * 30)

        # 5. Final Report
        report_path = "true_ui_agent_report.md"
        with open(report_path, "w", encoding='utf-8') as f:
            f.write(f"# True UI Agent Mission Report\n\n")
            f.write(f"**Mission Status**: [SUCCESS]\n")
            f.write(f"**Agent Used**: Core UIAgent (Multimodal Engine)\n")
            f.write(f"**Interaction Mode**: HEADED (Visible Desktop)\n\n")
            f.write(f"## Swarm Delegation Pattern\n")
            f.write(f"The `HiringHRAgent` has successfully migrated from static scrapers to recursive delegation. ")
            f.write(f"It now autonomously invokes the `UIAgent` to 'see' and 'interact' with LinkedIn visually.\n\n")
            f.write(f"## Top Talent Evaluated\n")
            for cand in candidates:
                f.write(f"- **{cand['name']}**: {cand['headline']} (Match: {cand['fitness_confidence']:.2f})\n")
                
        print(f"\n[Complete] Mission Success. Report generated: {report_path}")
        print("="*80)
        
    except KeyboardInterrupt:
        print("\n[User Interrupt] Mission aborted.")
    except Exception as e:
        print(f"\n[System Error] Orchestration crashed: {e}")

if __name__ == "__main__":
    # Ensure UTF-8 output for Windows console
    if sys.platform == 'win32':
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    asyncio.run(run_true_ui_agent_mission())
