# Write-up: Daily Reflection Tree
## Submission Scope

This submission covers both parts of the assignment:

- **Part A:** Design of the deterministic reflection tree with structured node data, branching logic, diagram, and explanation.
- **Part B:** Implementation of a runnable deterministic agent in Python CLI that executes the tree without runtime generative AI.

## 1. Problem Understanding

This assignment asks for a deterministic reflection system that helps a user examine one meaningful moment from their day. The tree must not rely on free-text interpretation or runtime LLM behavior. Instead, it must use fixed questions, predefined options, deterministic branching, and structured reflection outputs.

The system also needs to move through three reflective axes in sequence:

1. **Locus** — whether the person frames the situation more as externally caused or as something in which they still have agency  
2. **Orientation** — whether the person is relating to the situation mainly through expectation/entitlement or through contribution/responsibility  
3. **Radius** — whether the person is centered mainly on self-protection or is also able to include the wider human impact  

My goal was to design a tree that remains simple enough to inspect as data, but still meaningful enough to feel like a guided reflection rather than a quiz.

## 2. Design Approach

I designed the reflection flow as a sequence of structured node types:

- **start node** to begin the interaction
- **bridge nodes** to transition between sections naturally
- **question nodes** with fixed answer options
- **decision nodes** to evaluate accumulated signals
- **reflection nodes** to provide psychologically relevant feedback
- **summary node** to generate a final deterministic interpretation
- **end node** to close the session

The design intentionally avoids open text input. Every user response is selected from predefined options, and every path in the system is explicitly declared in the tree file.

## 3. Tree Logic

The tree progresses in this order:

### A. Intro
The user is first asked to recall one recent emotionally meaningful situation. This keeps the reflection grounded in a specific lived moment.

### B. Locus
The first section checks whether the user is mainly locating the cause and power outside themselves, or whether they still retain some sense of agency. This is important because the felt difference between helplessness and responsibility strongly shapes emotional interpretation.

### C. Orientation
The second section examines whether the user is approaching the situation through expectation (“what should have been given to me?”) or contribution (“what is needed from me here?”). This helps distinguish passive demand from constructive participation.

### D. Radius
The third section looks at the radius of concern: is the reflection mostly about self-protection, or does it include the effects on others too? This expands the reflection from personal reaction toward relational awareness.

### E. Final Summary
The final result is based on score dominance across the three axes. The summary is template-driven and deterministic.

## 4. Why This Structure Was Chosen

I chose this structure because it balances three things:

- **clarity for evaluation** — the whole system can be read directly from the JSON file
- **determinism** — every route is predefined and reproducible
- **psychological usefulness** — the questions and reflections are meant to gently surface agency, responsibility, and scope of concern

I also added bridge nodes so the system feels more like a guided reflection journey and less like a raw decision checklist.

## 5. Signals and Deterministic Branching

Each answer option can add one or more signals such as:

- `victim` or `victor`
- `entitlement` or `contribution`
- `self` or `other`

Decision nodes read the dominant score in an axis and move the user to the appropriate reflection path. If the scores tie, the system moves forward without forcing an artificial interpretation.

This makes the flow:
- interpretable
- easy to debug
- repeatable for the same answers

## 6. Guardrails Against Hallucination

Since the assignment explicitly encourages using AI carefully and asks for guardrails, I added the following protections:

- no runtime LLM usage
- no generative summaries
- no free-text user classification
- no random branching
- validation of the JSON tree before execution
- checks for missing nodes, broken links, duplicate IDs, and invalid option counts

These choices reduce ambiguity and make the behavior auditable.

## 7. Implementation Notes

The implementation is a simple Python CLI application.

Main files:
- `main.py` starts the program
- `loader.py` loads and validates the tree
- `state.py` stores answers, visited nodes, and scores
- `engine.py` runs the tree logic
- `summary.py` creates the final rule-based summary

The tree itself is stored in `tree/reflection-tree.json`, so the conversation structure is data-driven rather than hardcoded.

## 8. Strengths of the Current Version

Some strengths of the current submission are:

- clear separation between data and execution
- deterministic and inspectable behavior
- strong fit with the assignment constraints
- simple CLI interface for easy testing
- summary generated from structured reflection signals
- validation-based guardrails for reliability

## 9. What I Would Improve With More Time

With more time, I would improve the project in the following ways:

- add automatic transcript export
- create a Mermaid or image-based polished tree visualization
- include unit tests for routing and summary logic
- add a small web interface for easier interaction
- expand the summary templates to reflect more path-specific nuances
- refine the wording with feedback from real users to improve emotional tone

## 10. Conclusion

This project is a deterministic reflection tree designed to help a user examine one daily situation through agency, contribution, and radius of concern. It is intentionally data-first, rule-based, and auditable. The design prioritizes clarity, reproducibility, and psychological usefulness while staying within the assignment’s non-generative constraints.