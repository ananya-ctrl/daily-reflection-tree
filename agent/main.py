from loader import load_tree, get_nodes_map
from state import ReflectionState
from engine import run_tree


def main():
    tree_data = load_tree()
    nodes_map = get_nodes_map(tree_data)
    state = ReflectionState()

    run_tree(tree_data, nodes_map, state)


if __name__ == "__main__":
    main()