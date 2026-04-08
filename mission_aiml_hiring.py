import os
import sys
import json
import asyncio
from typing import Dict, List
from pulsar_swarm.orchestrator import PulsarSwarmOrchestrator
from pulsar_swarm.core.utils import pulsar_clean

class AIMLHiringMission:
    """
    Specialized 6-Phase Recruitment Mission for AI/ML Engineers.
    Uses Pulsar Swarm for sourcing, consensus, and strategic best-fit analysis.
    """
    def __init__(self):
        print("\n" + "="*80)
        print("  PULSAR MISSION: STRATEGIC AI/ML TALENT ACQUISITION")
        print("="*80)
        self.orchestrator = PulsarSwarmOrchestrator()
        
    async def execute(self, role: str = "AI/ML Engineer"):
        print(f"\n[Mission] Starting recruitment pipeline for: {role}")
        
        # ======================================================
        # PHASE 1: Signal Detection & Notionization
        # ======================================================
        print("\n" + "-"*50)
        print("  PHASE 1: NOTIONIZATION")
        print("-"*50)
        
        # Convert vague goal into a SystemReadyModel
        mission_model = self.orchestrator.cognitive.notionize(
            f"Strategic acquisition of {role} with deep expertise in LLMs, MLOps, and RAG architectures."
        )
        print(f"[Phase 1] Model ID: {mission_model.id} (Constants: {len(mission_model.constants)}, Variables: {len(mission_model.variables)})")

        # ======================================================
        # PHASE 2: Due Diligence Swarm Mobilization (Sourcing)
        # ======================================================
        print("\n" + "-"*50)
        print("  PHASE 2: DUE DILIGENCE (LinkedIn Sourcing)")
        print("-"*50)
        
        # Trigger HiringHRAgent with LinkedIn visually-integrated sourcing
        # We increase count to 5 for a better analysis pool
        sourcing_task = {
            "action": "source_talent",
            "role": role,
            "count": 5
        }
        
        # The HiringHRAgent.process_task handles the LinkedIn UI extraction
        sourcing_result = await self.orchestrator.hiring_agent.process_task(sourcing_task)
        
        if sourcing_result.get("status") != "CANDIDATES_SOURCED_AND_EVALUATED":
            print(f"[Phase 2] [FAILURE] Sourcing failed: {sourcing_result.get('reason')}")
            return
            
        candidates = sourcing_result.get("top_candidates", [])
        print(f"[Phase 2] [SUCCESS] Extracted {len(candidates)} candidates from LinkedIn.")

        # ======================================================
        # PHASE 3: Consensus & Strategic Assessment (Ranking)
        # ======================================================
        print("\n" + "-" * 50)
        print("  PHASE 3: STRATEGIC BEST-FIT ANALYSIS")
        print("-" * 50)
        
        analysis_report = []
        for cand in candidates:
            # 1. Cognitive Persona Profiling (Layer 03)
            # We treat their headline as a 'Stated Belief' of their capability
            persona = self.orchestrator.cognitive.build_persona_profile(
                name=cand['name'],
                role=cand['headline'],
                context={"role_target": role}
            )
            
            # 2. Strategic Synergy Calculation (Layer 05)
            # Formulate a 'Deal Proposal' - how well does this candidate fit Pulsar's needs?
            synergy = self.orchestrator.strategic.formulate_deal_structure(
                target_persona_id=persona.id,
                desired_asset="AI/ML Technical Leadership",
                our_offer="High-Autonomy Research Environment"
            )
            
            # Adjust intellectual depth based on specific AI keywords
            # (Adding a localized weights layer for this mission)
            lexicon_bonus = 0.0
            h = cand['headline'].lower()
            if "llm" in h or "gpt" in h or "generative" in h: lexicon_bonus += 0.2
            if "pytorch" in h or "tensorflow" in h: lexicon_bonus += 0.15
            if "ops" in h or "deployment" in h: lexicon_bonus += 0.1
            if "rag" in h or "vector" in h: lexicon_bonus += 0.2
            
            fitness_score = min(1.0, cand['fitness_confidence'] + lexicon_bonus)
            
            analysis_report.append({
                "name": cand['name'],
                "headline": cand['headline'],
                "url": cand['url'],
                "fitness_score": fitness_score,
                "intellectual_depth": cand['intellectual_depth'],
                "motive": persona.derived_motive.value,
                "synergy_score": synergy.synergy_score # Logic would be more complex in production
            })

        # Rank by fitness score
        analysis_report.sort(key=lambda x: x['fitness_score'], reverse=True)
        best_fit = analysis_report[0]

        # ======================================================
        # PHASE 4: Decision & Reporting
        # ======================================================
        print("\n" + "-"*50)
        print("  PHASE 4: FINAL DECISION")
        print("-"*50)
        print(f"[Phase 4] [RECOMMENDATION] Best Suit: {best_fit['name']}")
        print(f"  -> Score: {best_fit['fitness_score']:.2f}")
        print(f"  -> Reason: {best_fit['headline']}")

        # Output to file
        report_path = "talent_acquisition_report.md"
        with open(report_path, "w", encoding='utf-8') as f:
            f.write(f"# Pulsar Talent Acquisition Report: {role}\n\n")
            f.write(f"**Mission Status**: COMPLETED\n")
            f.write(f"**Best Fit Selection**: {best_fit['name']}\n\n")
            f.write(f"## Strategic Recommendation\n")
            f.write(f"The Pulsar Swarm has identified **{best_fit['name']}** as the optimal fit for the {role} position. ")
            f.write(f"With a fitness score of **{best_fit['fitness_score']:.2f}**, the candidate demonstrates high intellectual depth ")
            f.write(f"in the **{best_fit['motive']}** quadrant.\n\n")
            f.write("## Candidate Analysis Pool\n\n")
            f.write("| Rank | Name | Headline | Fitness | Depth |\n")
            f.write("| :--- | :--- | :--- | :--- | :--- |\n")
            for i, res in enumerate(analysis_report):
                f.write(f"| {i+1} | {res['name']} | {res['headline']} | {res['fitness_score']:.2f} | {res['intellectual_depth']:.2f} |\n")
            
        print(f"\n[Mission] Full report generated at: {report_path}")
        print("="*80)

async def main():
    # Ensure Gemini API Key is loaded
    from coding_agent.utils.config import GEMINI_API_KEY
    os.environ["GEMINI_API_KEY"] = GEMINI_API_KEY
    
    mission = AIMLHiringMission()
    await mission.execute("AI/ML Engineer")

if __name__ == "__main__":
    asyncio.run(main())
