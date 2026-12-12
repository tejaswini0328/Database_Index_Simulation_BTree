
from graphviz import Digraph


def create_btree_graph(tree, highlight_key=None):

    graph = Digraph("BTree")

    graph.attr(
        rankdir="TB",
        nodesep="0.5",
        ranksep="0.7"
    )

    graph.attr(
        "node",
        shape="plain",
        fontname="Arial"
    )

    # Recursively create nodes
    def add_node(node, path):

        node_id = f"node_{path}"

        cells = ""

        # Display keys inside the node
        if node.keys:

            for key in node.keys:

                if key == highlight_key:
                    color = "#FBBF24"
                else:
                    color = "#BFDBFE"

                cells += (
                    f'<TD BORDER="1" '
                    f'CELLPADDING="12" '
                    f'BGCOLOR="{color}">'
                    f'<B>{key}</B>'
                    f'</TD>'
                )

        else:

            cells = (
                '<TD BORDER="1" CELLPADDING="12">'
                'Empty'
                '</TD>'
            )

        label = (
            '<<TABLE BORDER="0" CELLBORDER="0" '
            'CELLSPACING="0">'
            f'<TR>{cells}</TR>'
            '</TABLE>>'
        )

        graph.node(node_id, label=label)

        # Connect parent with child nodes
        for i, child in enumerate(node.children):

            child_id = add_node(
                child,
                f"{path}_{i}"
            )

            graph.edge(node_id, child_id)

        return node_id

    add_node(tree.root, "root")

    return graph
