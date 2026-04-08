# FEATURE MANIFEST: Experiential Learning Architecture (v2.0)

This document establishes the official new capabilities added to the Microgravity agent codebase. 
**DO NOT HALLUCINATE OR SIMULATE ASYNCIO FEATURES.** Refer exactly to the following:

## 1. Deep-Labeled Task Schema (TaskID)
- **Location**: `coding_agent/ui_agent/planning/task_schema.py`
- **Capability**: Allows the agent to record a `ParameterizedTaskSchema` for any UI objective.
- **Cognitive Value**: Tracks **Process Constants** (fixed UI elements) and **Process Variables** (dynamic inputs like text to type) learned through repetition.

## 2. Multi-Path Optimization (PathID)
- **Location**: `coding_agent/ui_agent/planning/task_schema.py`
- **Capability**: Groups multiple successful execution graphs under a single `TaskID`.
- **Cognitive Value**: Allows the agent to compare different `path_id`s for efficiency and choose the optimal route.

## 3. Autonomous Error Distillation (ErrorID)
- **Location**: `coding_agent/subagents/path_analyzer_agent.py`
- **Capability**: Automatically analyzes episodes where the agent made a mistake but eventually recovered.
- **Cognitive Value**: Stores concise `ErrorRecord` objects within the schema. Next time a similar `TaskID` is initiated, the agent refers to `known_errors` to avoid the specific failing path.

## 4. Complexity & Planning
- **Capability**: Speculative planning via `propose_planned_schema()` and `discard_planned_schema()`.
- **Estimation**: Automatic order-of-magnitude step estimation (`estimated_total_steps`) to help the swarm allocate resources appropriately.

## 5. Tandem Browser-UI Coordination
- **Capability**: The UI Agent can invoke `delegate_to_browser_tool` for complex web-based objectives (e.g., deep site navigation, form interaction) while maintaining high-level control over the OS.
- **Cognitive Value**: Seamlessly transitions between OS-level automation (opening apps, file management) and optimized browser-level automation.
- **Guideline**: Use Browser Tool for complex web tasks; use UI Agent for navigation, non-browser apps, and cross-app orchestration.

## 6. General Desktop UI Mastery
- **Capability**: Full control over non-browser applications (Notepad, Telegram Desktop, Command Prompt, etc.).
- **Cognitive Value**: Not limited to web tasks; capable of end-to-end OS workflows including terminal interaction and file system navigation via GUI.
