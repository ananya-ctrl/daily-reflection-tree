import json
from pathlib import Path


def load_tree():
    base_dir = Path(__file__).resolve().parent.parent
    tree_path = base_dir / "tree" / "reflection-tree.json"

    with open(tree_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    validate_tree(data)
    return data


def get_nodes_map(tree_data):
    nodes = tree_data.get("nodes", [])
    return {node["id"]: node for node in nodes}


def validate_tree(tree_data):
    if "start_node" not in tree_data:
        raise ValueError("Tree is missing 'start_node'.")

    nodes = tree_data.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        raise ValueError("Tree must contain a non-empty 'nodes' list.")

    node_ids = set()
    for node in nodes:
        node_id = node.get("id")
        node_type = node.get("type")

        if not node_id:
            raise ValueError("A node is missing its 'id'.")
        if node_id in node_ids:
            raise ValueError(f"Duplicate node id found: {node_id}")
        node_ids.add(node_id)

        if not node_type:
            raise ValueError(f"Node '{node_id}' is missing 'type'.")

    if tree_data["start_node"] not in node_ids:
        raise ValueError("start_node does not exist in nodes list.")

    for node in nodes:
        validate_node(node, node_ids)


def validate_node(node, node_ids):
    node_id = node["id"]
    node_type = node["type"]

    allowed_types = {
        "start",
        "bridge",
        "question",
        "decision",
        "reflection",
        "summary",
        "end"
    }

    if node_type not in allowed_types:
        raise ValueError(f"Node '{node_id}' has invalid type '{node_type}'.")

    if node_type in {"start", "bridge", "reflection", "summary"}:
        if "next" not in node:
            raise ValueError(f"Node '{node_id}' is missing 'next'.")
        if node["next"] not in node_ids:
            raise ValueError(
                f"Node '{node_id}' points to unknown next node '{node['next']}'."
            )

    if node_type == "question":
        options = node.get("options")
        if not isinstance(options, list) or not (3 <= len(options) <= 5):
            raise ValueError(
                f"Question node '{node_id}' must have between 3 and 5 options."
            )

        for option in options:
            if "label" not in option:
                raise ValueError(f"A question option in '{node_id}' is missing 'label'.")
            if "next" not in option:
                raise ValueError(f"A question option in '{node_id}' is missing 'next'.")
            if option["next"] not in node_ids:
                raise ValueError(
                    f"Question node '{node_id}' points to unknown node '{option['next']}'."
                )

    if node_type == "decision":
        branches = node.get("branches")
        if not isinstance(branches, list) or not branches:
            raise ValueError(f"Decision node '{node_id}' must have branches.")

        if "decision_rule" not in node:
            raise ValueError(f"Decision node '{node_id}' is missing 'decision_rule'.")

        for branch in branches:
            if "when" not in branch:
                raise ValueError(f"A branch in '{node_id}' is missing 'when'.")
            if "next" not in branch:
                raise ValueError(f"A branch in '{node_id}' is missing 'next'.")
            if branch["next"] not in node_ids:
                raise ValueError(
                    f"Decision node '{node_id}' points to unknown node '{branch['next']}'."
                )