
from btree import BTree
from visualization import create_btree_graph


# Create B-Tree
tree = BTree(t=2)


# Insert sample values
values = [10, 20, 5, 6, 12, 30, 7, 17]

for value in values:
    tree.insert(value)


# Generate Graphviz diagram
graph = create_btree_graph(tree)

# Save as PNG image
graph.render(
    filename="btree_visualization",
    format="png",
    cleanup=True
)

print("B-Tree visualization generated successfully!")

print("Inserted keys:", tree.traverse())

print("Tree height:", tree.get_height())

print("Total nodes:", tree.count_nodes())
