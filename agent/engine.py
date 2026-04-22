from summary import build_summary


def get_user_choice(options):
    while True:
        print()
        for index, option in enumerate(options, start=1):
            print(f"{index}. {option['label']}")

        user_input = input("\nEnter your choice number: ").strip()

        if not user_input.isdigit():
            print("Please enter a valid number.")
            continue

        choice = int(user_input)

        if 1 <= choice <= len(options):
            return options[choice - 1]

        print("Choice out of range. Try again.")


def evaluate_decision(node, state):
    rule = node.get("decision_rule", "").strip()

    if rule == "dominant(locus)":
        result = state.dominant_locus()
    elif rule == "dominant(orientation)":
        result = state.dominant_orientation()
    elif rule == "dominant(radius)":
        result = state.dominant_radius()
    elif rule == "final_pattern":
        result = "always"
    else:
        raise ValueError(f"Unknown decision rule: {rule}")

    for branch in node.get("branches", []):
        if branch["when"] == result:
            return branch["next"]

    raise ValueError(f"No matching branch found for decision result: {result}")


def run_tree(tree_data, nodes_map, state):
    current_node_id = tree_data["start_node"]

    while True:
        node = nodes_map[current_node_id]
        state.visit(current_node_id)

        node_type = node["type"]
        text = node.get("text", "")

        print("\n" + "=" * 60)
        print(f"{node_type.upper()}: {text}")
        print("=" * 60)

        if node_type in ["start", "bridge", "reflection"]:
            current_node_id = node["next"]

        elif node_type == "question":
            selected_option = get_user_choice(node["options"])
            state.record_answer(node["id"], selected_option["label"])
            state.add_signals(selected_option.get("signals", {}))
            current_node_id = selected_option["next"]

        elif node_type == "decision":
            current_node_id = evaluate_decision(node, state)

        elif node_type == "summary":
            print()
            print(build_summary(state))
            current_node_id = node["next"]

        elif node_type == "end":
            print("\nSession ended.")
            break

        else:
            raise ValueError(f"Unsupported node type: {node_type}")