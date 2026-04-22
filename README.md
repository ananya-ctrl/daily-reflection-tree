# Daily Reflection Tree
A deterministic reflection system built as part of the DeepThought CultureTech recruitment assignment.

## Assignment Coverage

This submission completes both parts of the assignment:

- **Part A (Required):** Deterministic Daily Reflection Tree delivered as a structured JSON tree, visual diagram, and design write-up.
- **Part B (Optional):** Runnable Python CLI agent that loads the tree from file, validates it, walks the user through fixed-choice reflection, applies deterministic branching, tracks signals, and generates a rule-based final summary.
No LLM is used at runtime.


## Overview
This project models a structured daily reflection journey using a decision tree.  
The system helps a user reflect on one emotionally meaningful moment from their day across three axes:

1. **Locus** — victim vs victor  
2. **Orientation** — entitlement vs contribution  
3. **Radius** — self-centric vs altrocentric  

The project is fully deterministic:
- no LLM is used at runtime
- all questions have fixed options
- all branches are predefined
- the final summary is generated through rule-based logic

## Project Structure

```text
daily-reflection-tree/
├── tree/
│   ├── reflection-tree.json
│   └── tree-diagram.md
├── agent/
│   ├── main.py
│   ├── loader.py
│   ├── engine.py
│   ├── state.py
│   └── summary.py
├── transcripts/
├── README.md
├── write-up.md
├── requirements.txt
└── .gitignore
```

## Features
- JSON-based decision tree
- CLI-based reflection flow
- fixed-choice branching
- deterministic decision nodes
- score tracking across three axes
- reflection nodes for guided interpretation
- rule-based final summary
- validation guardrails for tree integrity

## How it Works

### The program:

1. loads the reflection tree from tree/reflection-tree.json
2. validates the structure before running
3. starts from the START node
4. shows questions and fixed options
5. tracks scores for:
6. victim / victor
7. entitlement / contribution
8. self / other
9. routes through reflection and decision nodes
10. prints a final deterministic reflection summary
11. Guardrails Against Hallucination

This project intentionally avoids runtime hallucination risk through the following design choices:

- no generative AI or LLM calls at runtime
- no free-text user input for classification
- predefined question options only
- deterministic routing rules
- schema validation for the tree file
- explicit score-based summary generation

## Run the Project

1. Open the project root folder and run:

python agent/main.py

If needed, use:
python3 agent/main.py

Tree Design Notes

The tree includes:

- start node
- bridge nodes
- question nodes
- decision nodes
- reflection nodes
- summary node
- end node

The reflection flow is designed to move in sequence through:

- locus
- orientation
- radius

This helps the user move from immediate experience toward a broader reflective understanding.

## Future Improvements
- export session transcripts automatically
- add unit tests
- support a simple web UI
- add richer summary templates
- provide tree visualization as image or Mermaid-rendered graph

## Sample Transcripts

Two example transcripts are included in the `transcripts/` folder:

- `persona-1-victim-entitled-selfcentric.md`
- `persona-2-victor-contributing-altrocentric.md`