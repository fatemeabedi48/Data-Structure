def find_leaf_nodes(tree):
    leaf_nodes = []
    for i, node in enumerate(tree):
        if node != -1:  # Ignore empty nodes
            left_child_index = 2 * i + 1
            right_child_index = 2 * i + 2
            
            # Check if node has children
            has_left_child = left_child_index < len(tree) and tree[left_child_index] != -1
            has_right_child = right_child_index < len(tree) and tree[right_child_index] != -1

            if not has_left_child and not has_right_child:
                leaf_nodes.append(node)
    return leaf_nodes

# Get input from the user
tree_input = input()

# Convert input to a list of integers, -1 is for empty node
tree = list(map(int, tree_input.split()))

# Find leaf nodes (nodes with no children)
leaf_nodes = find_leaf_nodes(tree)

# Print the result
print(*leaf_nodes)
