# Wisdom Hops Architecture

> **The Fundamental Insight:** Wisdom is not a thing you HAVE — it's a process you DO. Each hop doesn't add information; it adds STRUCTURE, CONDITIONALITY, and SELF-AWARENESS to existing information. An agent that does 7 hops on a topic doesn't know 7× more — it understands 7 layers deeper, including where its understanding breaks down.

---

## Table of Contents
1. [The Core Problem](#the-core-problem)
2. [Wisdom Hops — The Core Concept](#wisdom-hops---the-core-concept)
3. [Hop Operations — What Happens at Each Hop](#hop-operations---what-happens-at-each-hop)
   1. [Characterization](#1-characterization)
   2. [Classification](#2-classification)
   3. [Terminology Context & Scoping](#3-terminology-context--scoping)
   4. [Inclusion / Exclusion](#4-inclusion--exclusion)
   5. [Build / Discard](#5-build--discard)
   6. [Iteration](#6-iteration)
   7. [Conviction](#7-conviction)
   8. [Trigger Creation & Planning](#8-trigger-creation--planning)
   9. [Sophistication Level Understanding & Planning](#9-sophistication-level-understanding--planning)
   10. [Discernment Points — Noticing What Matters](#10-discernment-points--noticing-what-matters)
   11. [Outcome Focus — Single vs. Multi-Outcome Thinking](#11-outcome-focus--single-vs-multi-outcome-thinking)
4. [Wisdom Interrupts — The Correction Mechanism](#wisdom-interrupts---the-correction-mechanism)
5. [Wisdom Hop Pipeline — Architectural Structure](#wisdom-hop-pipeline---architectural-structure)
6. [Integration Points with Existing Framework](#integration-points-with-existing-framework)
7. [Implementation Plan](#implementation-plan)

---

## The Core Problem

AI agents rely on prompted LLM outputs for planning and reasoning. But LLMs have a pathological tendency to:

1. **Oversimplify** — collapse multi-dimensional problems into flat answers.
2. **Incomplete characterization** — capture the obvious, miss the subtle.
3. **Premature convergence** — lock onto the first plausible answer.
4. **Surface treatment** — process at the abstraction level of the prompt, not the level the **problem** needs.
5. **Flat reasoning** — no depth gradient: every consideration gets equal treatment regardless of how critical it is.

> [!NOTE]
> **Wisdom is DIFFERENT from knowledge.** Knowledge says *"X is true."* Wisdom says *"X is true in context C, but misleading in context D, and the boundary between C and D is fuzzy and shifts when pressure P is applied, and knowing WHEN you're near that boundary is more important than knowing X itself."*

Wisdom is the product of **iterative refinement under adversarial questioning** — it cannot be produced in a single LLM call.

---

## Wisdom Hops — The Core Concept

A **Wisdom Hop** is a discrete step where understanding DEEPENS. Not just "more information" but "better-structured, more nuanced, more conditionally-aware understanding."

Each hop takes raw or partially-refined understanding and subjects it to structured operations:

```mermaid
graph LR
    A["Raw LLM Output\nSurface-level flat answer"] --> B["Hop 1\nClassified & Bounded"]
    B --> C["Hop 2\nStress-tested & Refined"]
    C --> D["Hop N\nWisdom: Nuanced, Conditional, Self-aware"]
    
    style A fill:#f9f9f9,stroke:#333,stroke-width:2px,stroke-dasharray: 5 5
    style B fill:#e1f5fe,stroke:#4fc3f7,stroke-width:2px
    style C fill:#b3e5fc,stroke:#03a9f4,stroke-width:2px
    style D fill:#81d4fa,stroke:#0288d1,stroke-width:3px
```

---

## Hop Operations — What Happens at Each Hop

### 1. Characterization
**"What IS this, really?"**

Not just labeling — deeply understanding the NATURE of the thing:
- What TYPE of entity is it? (decision, observation, constraint, assumption, implication?)
- What LAYER does it live in? (factual, interpretive, strategic, meta?)
- Is it ATOMIC or COMPOSITE? (Can it be decomposed further?)
- Is it STABLE or VOLATILE? (Will it change if we look at it differently?)
- What is its BINDING to context? (Tight — only true HERE, or loose — generally applicable?)

> [!WARNING]
> **Anti-oversimplification mechanism:** Force multi-dimensional characterization. A thing is never JUST one type. If the characterization has fewer than 3 dimensions, it's probably oversimplified.

### 2. Classification
**"Where does this fit in the space of known patterns?"**

- **Taxonomic classification:** Which known category does it belong to?
- **Relational classification:** What is it LIKE? What is it NOT LIKE?
- **Hierarchical classification:** Is this a general case or a special case? Of what?
- **Novelty classification:** Is this genuinely new, or a disguised instance of something known?
- **Sophistication classification:** How deep is this concept? Surface / procedural / structural / systemic / paradoxical?

> [!WARNING]
> **Anti-oversimplification mechanism:** Require classification along MULTIPLE orthogonal axes. If you can only classify it one way, you don't understand it yet.

### 3. Terminology Context & Scoping
**"Are we using words as concrete anchors or fluid concepts?"**

A major source of AI hallucination and logical drift is treating fluid terminology as if it were concrete fact. Wisdom requires pinning down exactly *how* a term is being used in the current context.

- **Terminology Types:**
  - **Concrete Terminology:** Strict, unambiguous, measurable, physically grounded (e.g., "HTTP 404", "10 kilograms", "Database transaction").
  - **Fluid Terminology:** Context-dependent, culturally loaded, subjective, or abstract (e.g., "User-friendly", "High performance", "Fairness", "Scalable").

- **Scoping Operations:**
  - Locate the **Semantic Anchor:** What grounds this abstract term in reality for this specific problem? (e.g., anchoring "High performance" to "Response time < 200ms at 1k RPS").
  - Identify **Context Boundaries:** Where does this definition stop applying? (e.g., "Scalable" means something different to a startup vs. Google).
  - Detect **Semantic Drift:** Is the definition shifting mid-reasoning without acknowledgement?

> [!WARNING]
> **Anti-oversimplification mechanism:** Force explicit semantic anchoring for any fluid terminology critical to the outcome. If a fluid term is treated as a concrete fact without anchoring, it's a hallucination waiting to happen.

### 4. Inclusion / Exclusion
**"What belongs here and what doesn't? What are we CHOOSING to consider and ignore?"**

This is the most dangerous point for oversimplification. Every inclusion is an implicit exclusion. Every exclusion is a potential blind spot.

- **Explicit inclusions:** What must be inside the boundary?
- **Explicit exclusions:** What must be outside? WHY?
- **Boundary cases:** What is NEAR the boundary? These are where wisdom lives.
- **Excluded-but-relevant:** Things we chose to exclude but acknowledge matter.
- **Unknown exclusions:** Things we might be accidentally excluding without realizing.

> [!WARNING]
> **Anti-oversimplification mechanism:** Track exclusion JUSTIFICATIONS. Every exclusion must have a reason. "Not relevant" is not a reason — it's a claim that needs its own justification.

### 5. Build / Discard
**"What do we construct from this? What do we throw away?"**

Building is synthesis — combining characterized, classified, bounded elements into higher-order structures. Discarding is curation — removing what doesn't contribute to understanding.

- **Build operations:**
  - COMPOSE: Combine A + B into a richer AB
  - ABSTRACT: Extract general principle from specifics
  - INSTANTIATE: Create specific instance from general principle
  - CONNECT: Link previously unrelated elements
  - LAYER: Stack understanding at multiple levels simultaneously
- **Discard operations:**
  - PRUNE: Remove redundant paths
  - COLLAPSE: Merge near-identical elements
  - DEFER: Set aside for later, not discard permanently
  - CONTRADICT: Remove elements that conflict with higher-confidence elements
  - DECAY: Reduce confidence in stale/unvalidated elements

> [!WARNING]
> **Anti-oversimplification mechanism:** Every discard must pass the "regret test" — would discarding this cause a problem if the excluded element turns out to matter?

### 6. Iteration
**"How many passes does this need?"**

Wisdom is NOT achievable in one pass. But not everything needs deep iteration.

- **Iteration depth estimation:**
  - Complexity class: trivial (1 hop) / moderate (2-3) / deep (4-6) / fundamental (7+)
  - Novelty factor: known pattern (fewer hops) vs. genuinely new (more hops)
  - Stakes: low stakes → fewer hops acceptable; high stakes → MUST iterate deeply
  - Confidence gradient: stop iterating when improvement per hop drops below threshold
- **Iteration strategies:**
  - DEPTH_FIRST: Pursue one aspect deeply before broadening
  - BREADTH_FIRST: Survey all aspects shallowly, then deepen the most important
  - ADVERSARIAL: Each hop attempts to BREAK the previous hop's conclusion
  - DIALECTICAL: Thesis → Antithesis → Synthesis, repeat
  - SPIRAL: Same topic at increasing sophistication levels

> [!WARNING]
> **Anti-oversimplification mechanism:** Set a MINIMUM iteration depth based on complexity. Never output a "wisdom" result from fewer hops than the minimum.

### 7. Conviction
**"How sure should we be, and are we sure for the RIGHT reasons?"**

Conviction is NOT the same as confidence. Confidence says "P(correct) = 0.8." Conviction says "I have tested this from 5 angles, it has survived adversarial questioning, I understand its limitations, and I know WHAT WOULD change my mind."

- **Conviction components:**
  - **Evidence quality:** Direct observation vs. inference vs. hearsay vs. assumption
  - **Adversarial survival:** Has this conclusion survived attempts to break it?
  - **Boundary awareness:** Do I know where this STOPS being true?
  - **Falsifiability:** Can I state what would DISPROVE this?
  - **Stability:** Would small perturbations in inputs change the conclusion?

- **Conviction levels:**
  - TENTATIVE: Plausible but untested (1-2 hops)
  - DEVELOPING: Some evidence, some testing (3-4 hops)
  - GROUNDED: Well-tested, boundaries known (5-6 hops)
  - HARDENED: Survived adversarial stress-testing (7+ hops)
  - PARADOX-AWARE: Knows its own contradictions and lives with them (deep wisdom)

> [!WARNING]
> **Anti-oversimplification mechanism:** NEVER allow GROUNDED or higher conviction from fewer than 5 hops.

### 8. Trigger Creation & Planning
**"When should this wisdom FIRE?"**

Wisdom that sits unused is just knowledge. Wisdom must create TRIGGERS — conditions under which it activates and influences decision-making.

- **Wisdom triggers:**
  - RECOGNITION trigger: "When I see pattern X, apply wisdom W"
  - CONTRADICTION trigger: "When observation O conflicts with wisdom W, re-examine"
  - DECAY trigger: "Wisdom W hasn't been validated in N days — schedule re-examination"
  - COMPOSITION trigger: "When wisdoms W1 and W2 are both active, check for interactions"
  - ESCALATION trigger: "When confidence in wisdom W drops below T, alert"
- **Trigger creation planning:**
  - What CONTEXT activates this wisdom?
  - What SIGNALS indicate this wisdom is relevant?
  - What COUNTER-SIGNALS would indicate it's being misapplied?
  - Does this trigger COMPOSE with other triggers?
  - How often should this trigger fire before we consider it "over-triggering"?

### 9. Sophistication Level Understanding & Planning
**"How deep does this problem NEED to be understood?"**

Not every problem needs maximum sophistication. Applying deep wisdom to a trivial problem wastes resources. Applying trivial reasoning to a deep problem creates disasters.

**Sophistication levels:**

| Level | Name | What It Means | Example |
| --- | --- | --- | --- |
| 0 | **Reflex** | Pre-computed response, no reasoning | "If error, retry" |
| 1 | **Procedural** | Follow a known procedure | "Parse input, validate, process" |
| 2 | **Analytical** | Apply analysis to understand | "Why did this fail? Trace the cause" |
| 3 | **Structural** | Understand the system that produced it | "This fails because the architecture has X flaw" |
| 4 | **Systemic** | Understand the system of systems | "X flaw exists because of pressure P on system S" |
| 5 | **Paradoxical** | Hold contradictions without resolving them | "Both solutions are correct and they contradict each other — the real insight is that the problem is ill-posed" |
| 6 | **Generative** | Create NEW frameworks for understanding | "None of the existing categories fit — we need a new concept" |

- **Sophistication planning:**
  - Estimate minimum sophistication needed.
  - Estimate cost of reaching each level (in hops × cognitive budget).
  - Identify when the current sophistication is INSUFFICIENT (wisdom interrupt).
  - Track sophistication achieved vs. sophistication needed per topic.
  - Plan sophistication INVESTMENTS — which topics should we deepen?

### 10. Discernment Points — Noticing What Matters
**"What subtle distinction did I just notice, and should it seed future learning?"**

Discernment is the act of NOTICING — seeing that two things that LOOK the same ARE different, or that an exception to a pattern IS the pattern at a deeper level. These moments are where real learning happens, and they must be **captured, recorded, and seeded** into the system's growing wisdom.

- **Discernment types:**
  - **DISTINCTION:** "A looks like B but differs in dimension D" — noticing a difference.
  - **EXCEPTION_THAT_PROVES:** "This exception to rule R actually reveals deeper rule R'" — seeing through the surface.
  - **HIDDEN_SIMILARITY:** "A and B look different but share structure S" — seeing past surface differences.
  - **BOUNDARY_MARKER:** "The transition from behavior X to behavior Y happens at condition C" — locating boundaries.
  - **ABSENCE_SIGNAL:** "The fact that X is NOT present is itself informative" — noticing what's missing.
  - **CONDITIONAL_FLIP:** "X is true when C holds, but X becomes harmful when C doesn't hold" — context sensitivity.

- **Seedability — when does a discernment point get seeded into learning?**
  - IMMEDIATE seed: High-stakes situation where the distinction matters NOW.
  - CONFIRMED seed: The discernment was validated by outcome ( we were right to notice it).
  - PATTERN seed: The same discernment appeared 3+ times — it's not a one-off.
  - CROSS-DOMAIN seed: The discernment in domain A also applies in domain B (analogue transfer).
  - REQUESTED seed: An agent explicitly flagged this as "noteworthy for future".

- **What gets seeded:**
  - The distinction itself (what was noticed).
  - The CONTEXT in which it was noticed (so it can be re-activated in similar contexts).
  - The IMPORTANCE of the distinction (how much did it change understanding?).
  - The TRIGGER conditions (when should future agents be reminded of this?).
  - Whether it should MODIFY an existing wisdom or CREATE a new one.

- **Integration with learning:**
  - Discernment points feed into `DiscernmentModel` from L6 of the epistemic framework.
  - High-value discernment points become `ComputationalShortcut`s in implicit representations.
  - Recurring discernment patterns become new `TreatmentSOP` phases.
  - Cross-domain discernment points become `AnalogueVocabularyEntry` candidates.
  - Discernment quality becomes a tracked dimension in `TrustScore`.

> [!WARNING]
> **Anti-oversimplification mechanism:** If a wisdom pipeline produces a result with ZERO discernment points recorded, fire `DISCERNMENT_DEFICIT` interrupt — the agent didn't notice anything subtle, which means it probably missed something.

### 11. Outcome Focus — Single vs. Multi-Outcome Thinking
**"Am I tunneling toward ONE outcome, or holding space for MANY?"**

This is perhaps the most impactful lever against oversimplification. When an agent fixates on a SINGLE outcome, it collapses the entire abstract surface into one point — losing degrees of freedom, alternative search paths, execution variations, and analytical breadth. Multi-outcome thinking deliberately holds MULTIPLE possible endpoints open, creating a much broader surface for:

- **Thinking:** Multiple outcomes = multiple reasoning directions explored simultaneously.
- **Searching:** Searching for solutions to 3 outcomes finds paths that satisfy none, some, or all — much richer than searching for just one.
- **Execution:** Actions that serve multiple outcomes are more robust than actions tunneled to one.
- **Analysis:** Multi-outcome analysis reveals trade-offs, synergies, and hidden interactions.
- **Degrees of freedom:** Each additional outcome opens new axes of variation.

#### Outcome Cardinality

| Mode | Outcomes | Abstract Surface | When to Use |
| --- | --- | --- | --- |
| **SINGULAR** | 1 target | Narrow — point optimization | When the goal is perfectly clear and unchanging |
| **DUAL** | 2 targets | Trade-off surface (1D curve) | When there's a known tension (speed vs. quality) |
| **TRIAD** | 3 targets | Trade-off manifold (2D surface) | When multiple stakeholder goals compete |
| **MULTI** | 4-7 targets | High-dimensional manifold | Strategic planning, architecture decisions |
| **OPEN** | Unknown count | Exploratory — outcomes DISCOVERED | Research, novel problem spaces, creative work |

#### Outcome Focus per Pipeline Phase
- **RECEPTION:** Start OPEN — don't pre-commit to what "success" looks like.
- **BOUNDING:** Transition to MULTI — identify all the outcomes that matter.
- **CONSTRUCTION:** DUAL or TRIAD — build structures that serve 2-3 key outcomes simultaneously.
- **CONVICTION:** Test conviction against EACH outcome independently — a conclusion might be wise for outcome A but naive for outcome B.
- **ACTIVATION:** Create triggers that DIFFERENTIATE by outcome — "use this wisdom when pursuing outcome X, modify it for outcome Y".

#### Outcome Interaction Types
- **SYNERGY:** Pursuing A also advances B (win-win).
- **TRADE-OFF:** More of A means less of B (zero-sum).
- **INDEPENDENCE:** A and B don't interact (parallelizable).
- **PRECONDITION:** A must be satisfied before B is achievable.
- **INTERFERENCE:** Pursuing A actively harms B (must choose).
- **EMERGENCE:** Pursuing A and B together produces unexpected outcome C.

> [!WARNING]
> **Anti-oversimplification mechanism:** If an agent is operating in SINGULAR mode for a problem that should be MULTI or higher, fire `SINGLE_OUTCOME_TUNNEL` interrupt.
>
> Signs of inappropriate singular focus:
> - Multiple stakeholders mentioned but only one outcome tracked.
> - Trade-offs acknowledged verbally but not modeled structurally.
> - "Optimal" used without specifying optimal FOR WHAT.
> - Only one success metric defined for a multi-dimensional problem.

---

## Wisdom Interrupts — The Correction Mechanism

**A Wisdom Interrupt fires when the agent detects it is operating at insufficient depth.**

### Interrupt Types

| Interrupt | When It Fires | What It Does |
| --- | --- | --- |
| **OVERSIMPLIFICATION** | Characterization has < 3 dimensions | Forces re-characterization |
| **PREMATURE_CONVERGENCE** | Conviction claimed before min hops | Resets to earlier hop |
| **SEMANTIC_DRIFT** | Fluid terminology treated as concrete fact | Forces semantic anchoring & scoping |
| **BOUNDARY_BLINDNESS** | No exclusion justifications recorded | Forces explicit boundary analysis |
| **DEPTH_MISMATCH** | Problem sophistication > current analysis level | Escalates required hops |
| **FLAT_TREATMENT** | All elements given equal weight | Forces priority/importance ranking |
| **MISSING_ADVERSARIAL** | No contradiction attempts recorded | Triggers adversarial hop |
| **STALE_CONVICTION** | Wisdom not validated within decay period | Triggers re-examination |
| **COMPOSITION_CONFLICT** | Two active wisdoms contradict | Triggers dialectical resolution |
| **UNKNOWN_UNKNOWNS** | Too few "I don't know" acknowledgments | Forces epistemic humility pass |
| **DISCERNMENT_DEFICIT** | Zero discernment points recorded in pipeline | Forces notice-what's-subtle pass |
| **SINGLE_OUTCOME_TUNNEL** | Multi-dimensional problem treated with singular focus | Forces outcome expansion |

### Interrupt Resolution Protocol

```mermaid
graph TD
    A["1. DETECT\nInterrupt fires"] --> B["2. DIAGNOSE\nWhich hop operation was insufficient?"]
    B --> C["3. REWIND\nGo back to the appropriate hop"]
    C --> D["4. DEEPEN\nApply the relevant operation at higher sophistication"]
    D --> E["5. VALIDATE\nCheck that the interrupt condition is now resolved"]
    E --> F["6. PROPAGATE\nUpdate downstream conclusions affected by the change"]
    F --> G["7. LOG\nRecord the interrupt for future pattern recognition"]
    
    style A fill:#ffebee,stroke:#d32f2f,stroke-width:2px
    style B fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    style C fill:#e8f5e9,stroke:#388e3c,stroke-width:2px
    style D fill:#e8f5e9,stroke:#388e3c,stroke-width:2px
    style E fill:#e1f5fe,stroke:#0288d1,stroke-width:2px
    style F fill:#e3f2fd,stroke:#1976d2,stroke-width:2px
    style G fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
```

---

## Wisdom Hop Pipeline — Architectural Structure

### Per-Topic Wisdom Pipeline

```mermaid
graph TB
    INPUT["INPUT:\nTopic/Decision/Claim from LLM or Agent"] --> P1
    
    subgraph Pipeline ["Wisdom Processing Pipeline"]
        direction TB
        
        P1["Phase 1 — RECEPTION"]
        P2["Phase 2 — BOUNDING"]
        P3["Phase 3 — CONSTRUCTION"]
        P4["Phase 4 — CONVICTION"]
        P5["Phase 5 — ACTIVATION"]
        
        P1 --> P2
        P2 --> P3
        P3 --> P4
        P4 --> P5
    end
    
    subgraph Monitor ["CONTINUOUS: Wisdom Interrupt Monitor"]
        direction TB
        M1["Watches all phases for\noversimplification signals"]
        M2["Fires interrupts as needed\nForces rewinds"]
        M3["Logs interrupt patterns\nfor meta-learning"]
        
        M1 -.-> M2
        M2 -.-> M3
    end
    
    Monitor -.-> |"Monitors & Interrupts"| Pipeline
    
    style INPUT fill:#eceff1,stroke:#607d8b,stroke-width:2px
    style P1 fill:#e8eaf6,stroke:#3f51b5,stroke-width:2px
    style P2 fill:#e8eaf6,stroke:#3f51b5,stroke-width:2px
    style P3 fill:#e8eaf6,stroke:#3f51b5,stroke-width:2px
    style P4 fill:#e8eaf6,stroke:#3f51b5,stroke-width:2px
    style P5 fill:#e8eaf6,stroke:#3f51b5,stroke-width:2px
    style Monitor fill:#fffde7,stroke:#fbc02d,stroke-width:2px,stroke-dasharray: 5 5
```

**Pipeline Details:**
* **Phase 1 — RECEPTION:** Characterize (multi-dimensional typing), Classify (taxonomic + relational + novelty), Define Terminology Context & Scope (concrete vs. fluid), Estimate required sophistication level.
* **Phase 2 — BOUNDING:** Inclusion/Exclusion analysis (what's in/out & why), Boundary case identification, Unknown exclusion scan.
* **Phase 3 — CONSTRUCTION:** Build/Discard operations (compose, connect, layer, prune, defer), Iteration planning (how many hops needed?), Adversarial pass.
* **Phase 4 — CONVICTION:** Evidence quality assessment, Adversarial survival check, Boundary awareness validation, Falsifiability statement, Conviction assignment.
* **Phase 5 — ACTIVATION:** Trigger creation & composition planning, Sophistication tracking update, Integration into WorldModelRepresentation.

### Cross-Topic Wisdom Network

Individual wisdoms connect into a **NETWORK**:
- **Support links:** Wisdom A strengthens wisdom B.
- **Contradiction links:** A and B can't both be fully true.
- **Composition links:** A + B together yield insight C that neither has alone.
- **Hierarchy links:** A is a special case of B.
- **Dependency links:** A is only valid when B also holds.
- **Succession links:** A evolves into B under conditions C.

This network IS the `JustificationNetwork` from Layer 7.5, but at the wisdom level rather than justification level. The `BigPictureTopology` from Layer 7.6 tracks how these wisdom topics cluster and relate.

---

## Integration Points with Existing Framework

| Existing Module | How Wisdom Hops Enhance It |
|---|---|
| **Epistemic Framework (L7)** | `JustificationModel` now requires wisdom hop depth. Justifications without sufficient hops are flagged. |
| **Justification Coherence (L7.5)** | Coherence analysis uses wisdom conviction levels and hop counts to weight justifications. |
| **Big Picture Topology (L7.6)** | Topic nodes carry sophistication levels and wisdom hop histories. |
| **Capability Tracker** | Meta-cognitive faculties track per-agent wisdom depth capabilities. |
| **Trust Hierarchy** | Trust scores incorporate wisdom depth — agents that consistently produce shallow wisdom lose trust. |
| **Treatment SOPs** | Treatment protocols include minimum wisdom hop requirements per entity type. |
| **Implicit Representations** | Mature wisdom (HARDENED+) can be compacted into implicit representations. |
| **Inter-Layer Fabric** | Wisdom interrupts trigger cross-layer re-evaluations. |

---

## Implementation Plan

### Phase 1: Core Wisdom Types (`models/wisdom_hops.py`)
- `WisdomHopType` enum — characterize, classify, include/exclude, build/discard, iterate, convict, trigger, sophisticate
- `WisdomHop` — single hop record with inputs, operation, outputs, depth gained
- `WisdomInterruptType` enum — the 9+ interrupt types above
- `WisdomInterrupt` — interrupt record with detection, diagnosis, resolution
- `WisdomConvictionLevel` enum — tentative through paradox-aware
- `SophisticationLevel` enum — reflex through generative (7 levels)
- `WisdomPipeline` — orchestrates the 5-phase pipeline per topic

### Phase 2: Wisdom Network
- `WisdomNode` — a single piece of wisdom with hop history, conviction, sophistication
- `WisdomLink` — typed connection between wisdom nodes (support, contradiction, composition, etc.)
- `WisdomNetwork` — the graph of all wisdoms with query methods

### Phase 3: Interrupt Engine
- `WisdomInterruptMonitor` — watches active reasoning for oversimplification signals
- Plugs into the existing `ControlStructureAuditor` from `capability_tracker.py`
- Auto-fires interrupts, manages resolution, logs patterns

### Phase 4: Integration
- Wire into `WorldModelRepresentation` as `wisdom_engine`
- Connect to `TrustHierarchy` — wisdom depth affects trust
- Connect to `JustificationCoherenceAnalyzer` — conviction levels weight coherence
- Connect to `BigPictureTopology` — sophistication tracking per topic
