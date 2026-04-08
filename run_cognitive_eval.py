import json
import os
import sys
import hashlib

# Add workspace to path
if os.getcwd() not in sys.path:
    sys.path.insert(0, os.getcwd())

def calculate_vocabulary_depth(text: str) -> float:
    """
    Standalone Cognitive 'Idea Spectrum' scorer.
    Measures specialization depth based on domain-specific keyword density.
    Returns a score 0-100.
    """
    # Domain keywords for "Machine Operator Extrusion Machinery"
    domain_keywords = {
        # High-value (direct match)
        "extrusion": 15, "extruder": 15, "machine operator": 12,
        "plastic": 8, "moulding": 10, "injection": 8,
        "cnc": 6, "vmc": 6, "pet": 7, "abs": 5, "hips": 5,
        "pp": 4, "manufacturing": 5, "processing": 5,
        # Medium-value (adjacent skills)
        "lamination": 6, "coating": 5, "blow moulding": 10,
        "precision machining": 8, "supervisor": 4, "engineer": 3,
        "operator": 6, "production": 4, "quality": 3,
        # Low-value (general)
        "industry": 2, "technical": 2, "skilled": 2, "experienced": 2,
    }
    
    text_lower = text.lower()
    score = 0
    matched = []
    for keyword, weight in domain_keywords.items():
        if keyword in text_lower:
            score += weight
            matched.append(keyword)
    
    # Cap at 100
    final_score = min(100.0, score)
    return final_score

def main():
    print("==================================================")
    print("   PULSAR MISSION: COGNITIVE TALENT EVALUATION")
    print("==================================================")
    print("\nPhase 1: Loading visually-extracted LinkedIn candidates...")
    
    with open("linkedin_candidates.json", "r", encoding="utf-8") as f:
        candidates = json.load(f)
    
    print(f"Loaded {len(candidates)} candidates from visual extraction.\n")
    
    role = "Machine Operator Extrusion Machinery"
    print(f"Phase 2: Running Cognitive 'Idea Spectrum' evaluation for role: {role}\n")
    
    evaluated = []
    for i, cand in enumerate(candidates):
        # Combine headline + current_role for richer evaluation
        eval_text = f"{cand.get('headline', '')} {cand.get('current_role', '')}"
        depth_score = calculate_vocabulary_depth(eval_text)
        fitness = min(0.95, (depth_score / 100.0) * 0.7 + 0.25)
        
        profile = {
            "rank": i + 1,
            "name": cand.get("name"),
            "headline": cand.get("headline"),
            "location": cand.get("location", "Unknown"),
            "current_role": cand.get("current_role", ""),
            "url": cand.get("url"),
            "intellectual_depth": depth_score,
            "fitness_confidence": round(fitness, 2)
        }
        evaluated.append(profile)
        print(f"  [{i+1}] {profile['name']}")
        print(f"      Headline: {profile['headline'][:80]}...")
        print(f"      Depth: {depth_score}/100 | Confidence: {fitness:.0%}\n")
    
    # Sort by depth score descending
    evaluated.sort(key=lambda x: x["intellectual_depth"], reverse=True)
    for i, e in enumerate(evaluated):
        e["rank"] = i + 1
    
    result = {
        "status": "CANDIDATES_SOURCED_AND_EVALUATED",
        "role_target": role,
        "source": "LinkedIn Visual Extraction (Microgravity UI Agent)",
        "top_candidates": evaluated
    }
    
    # Save results
    with open("hiring_output.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    
    print("==================================================")
    print("             MISSION DEBRIEF / RESULTS")
    print("==================================================")
    print(f"\nRole: {role}")
    print(f"Candidates Evaluated: {len(evaluated)}")
    print(f"\nRanked Results (Best -> Worst):")
    for e in evaluated:
        print(f"  #{e['rank']} {e['name']} - Depth: {e['intellectual_depth']}/100 ({e['fitness_confidence']:.0%} confidence)")
    
    print(f"\nTop Recommendation: {evaluated[0]['name']}")
    print(f"   -> {evaluated[0]['headline']}")
    print(f"\nMISSION SUCCESS. Results saved to hiring_output.json")

if __name__ == "__main__":
    main()
