import json
import os
import sys
import logging

# Setup file-based logging to avoid Windows terminal encoding issues
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(name)s] %(message)s',
    handlers=[
        logging.FileHandler('hiring_mission.log', mode='w', encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
log = logging.getLogger("PULSAR")

# Add workspace to path
if os.getcwd() not in sys.path:
    sys.path.insert(0, os.getcwd())

def calculate_vocabulary_depth(text: str) -> float:
    """
    Cognitive 'Idea Spectrum' scorer.
    Measures specialization depth based on domain-specific keyword density.
    """
    domain_keywords = {
        "pytorch": 15, "tensorflow": 15, "jax": 15, "keras": 10,
        "transformer": 15, "llm": 15, "rag": 15, "stable diffusion": 12,
        "cnn": 8, "rnn": 8, "cuda": 12, "nlp": 10, "vision": 10,
        "reinforcement": 12, "fine-tuning": 10, "lora": 12, "quantization": 12,
        "bert": 10, "gpt": 10, "langchain": 10, "llamaindex": 10,
        "hugging face": 10, "ml": 5, "dl": 5, "ai": 3,
        "python": 4, "scikit": 8, "pandas": 4, "numpy": 4,
    }
    
    text_lower = text.lower()
    score = 0
    matched = []
    for keyword, weight in domain_keywords.items():
        if keyword in text_lower:
            score += weight
            matched.append(keyword)
    
    return min(100.0, score), matched

def main():
    log.info("=" * 60)
    log.info("   PULSAR MISSION: AI/ML TALENT SOURCING")
    log.info("=" * 60)
    
    # --- PHASE 0: Vault Check ---
    log.info("")
    log.info("--- PHASE 0: SECURE VAULT INITIALIZATION ---")
    from pulsar_swarm.core.vault import vault
    li_user = vault.get_secret("LINKEDIN_USER")
    li_pass = vault.get_secret("LINKEDIN_PASS")
    if li_user:
        log.info(f"Vault loaded LINKEDIN_USER: {li_user[:5]}***")
    else:
        log.info("WARNING: No LINKEDIN_USER in vault!")
    if li_pass:
        log.info(f"Vault loaded LINKEDIN_PASS: {'*' * len(li_pass)}")
    else:
        log.info("WARNING: No LINKEDIN_PASS in vault!")
    
    # --- PHASE 1: Visual Extraction ---
    log.info("")
    log.info("--- PHASE 1: VISUAL EXTRACTION (LinkedIn UI Agent) ---")
    log.info("Target Role: AI/ML Engineer")
    
    import asyncio
    from coding_agent.ui_agent.integrations.linkedin_sourcing_service import LinkedInSourcingService
    
    ui_service = LinkedInSourcingService(headless=False)
    
    try:
        candidates = asyncio.run(
            ui_service.search_candidates("AI/ML Engineer Generative AI", count=5)
        )
    except Exception as e:
        log.error(f"UI Extraction Error: {e}")
        candidates = []
    
    log.info(f"Visual Extraction Result: {len(candidates)} candidates found")
    for i, c in enumerate(candidates):
        log.info(f"  [{i+1}] {c.get('name', 'N/A')} | {c.get('headline', 'N/A')[:60]}")
    
    if not candidates:
        log.info("No candidates from live extraction. Loading cached data...")
        if os.path.exists("linkedin_candidates.json"):
            with open("linkedin_candidates.json", "r", encoding="utf-8") as f:
                candidates = json.load(f)
            log.info(f"Loaded {len(candidates)} cached candidates from linkedin_candidates.json")
        else:
            log.error("No cached candidates available. MISSION ABORTED.")
            return
    else:
        # Save fresh extraction
        with open("linkedin_candidates.json", "w", encoding="utf-8") as f:
            json.dump(candidates, f, indent=2)
        log.info("Fresh candidates saved to linkedin_candidates.json")
    
    # --- PHASE 2: Cognitive Evaluation ---
    log.info("")
    log.info("--- PHASE 2: COGNITIVE 'IDEA SPECTRUM' EVALUATION ---")
    
    role = "AI/ML Engineer"
    evaluated = []
    
    for i, cand in enumerate(candidates):
        eval_text = f"{cand.get('headline', '')} {cand.get('current_role', '')}"
        depth_score, matched_keywords = calculate_vocabulary_depth(eval_text)
        fitness = min(0.95, (depth_score / 100.0) * 0.7 + 0.25)
        
        profile = {
            "rank": i + 1,
            "name": cand.get("name"),
            "headline": cand.get("headline"),
            "location": cand.get("location", "Unknown"),
            "current_role": cand.get("current_role", ""),
            "url": cand.get("url"),
            "intellectual_depth": depth_score,
            "fitness_confidence": round(fitness, 2),
            "matched_keywords": matched_keywords
        }
        evaluated.append(profile)
        
        log.info(f"  Candidate #{i+1}: {profile['name']}")
        log.info(f"    Headline: {profile['headline']}")
        log.info(f"    Matched Keywords: {matched_keywords}")
        log.info(f"    Depth Score: {depth_score}/100")
        log.info(f"    Fitness Confidence: {fitness:.0%}")
        log.info("")
    
    # Sort by depth score
    evaluated.sort(key=lambda x: x["intellectual_depth"], reverse=True)
    for i, e in enumerate(evaluated):
        e["rank"] = i + 1
    
    result = {
        "status": "CANDIDATES_SOURCED_AND_EVALUATED",
        "role_target": role,
        "source": "LinkedIn Visual Extraction (Microgravity UI Agent)",
        "top_candidates": evaluated
    }
    
    with open("hiring_output.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    
    # --- PHASE 3: Mission Debrief ---
    log.info("")
    log.info("--- PHASE 3: MISSION DEBRIEF ---")
    log.info(f"Role: {role}")
    log.info(f"Candidates Evaluated: {len(evaluated)}")
    log.info("")
    log.info("RANKED RESULTS:")
    for e in evaluated:
        log.info(f"  #{e['rank']} {e['name']:25s} | Depth: {e['intellectual_depth']:5.0f}/100 | Confidence: {e['fitness_confidence']:.0%}")
    
    log.info("")
    if evaluated:
        log.info(f"TOP RECOMMENDATION: {evaluated[0]['name']}")
        log.info(f"  -> {evaluated[0]['headline']}")
    else:
        log.info("No candidates to recommend.")
    
    log.info("")
    log.info("MISSION SUCCESS. Results -> hiring_output.json | Logs -> hiring_mission.log")
    log.info("=" * 60)


if __name__ == "__main__":
    main()
