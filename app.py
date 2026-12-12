
import streamlit as st
import pandas as pd
from graphviz import Digraph
from btree import BTree
from visualization import create_btree_graph
import database as db
from btree import BTree
from visualization import create_btree_graph

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="B-Tree Database Simulator",
    page_icon="🌳",
    layout="wide"
)

# Create database table
db.create_table()

# Initialize B-Tree only once per session
if "btree" not in st.session_state:
    st.session_state.btree = BTree(t=2)
    st.session_state.btree_highlight = None


# -------------------------------
# SIDEBAR
# -------------------------------

st.sidebar.title("🌳 B-Tree Simulator")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Student Records",
        "Database Information",
        "B-Tree Visualizer"
    ]
)
st.sidebar.markdown("---")
st.sidebar.caption("Advanced Data Structures")
st.sidebar.caption("M.Tech Project")


# -------------------------------
# DASHBOARD
# -------------------------------

if page == "Dashboard":

    st.title("Database Index Simulation Using B-Tree")

    st.write(
        "An interactive application to understand "
        "database indexing using B-Tree data structures."
    )

    records = db.get_all_students()

    total_students = len(records)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Students",
        total_students
    )

    col2.metric(
        "Database Status",
        "Connected"
    )

    col3.metric(
        "Index Status",
        "Not Implemented"
    )

    st.markdown("---")

    st.subheader("System Architecture")

    graph = Digraph()
    graph.attr(rankdir="LR")

    graph.node("User", "User Interface")
    graph.node("App", "Streamlit Application")
    graph.node("DB", "SQLite Database")
    graph.node("BT", "B-Tree Index (Phase 2)")

    graph.edge("User", "App")
    graph.edge("App", "DB")
    graph.edge("App", "BT", style="dashed")

    st.graphviz_chart(graph)

    st.info(
        "B-Tree indexing will be implemented "
        "in the next development phase."
    )

    st.subheader("Recent Student Records")

    if records:
        st.dataframe(
            pd.DataFrame(records),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No student records available yet.")

# ==========================================
# DATABASE AND B-TREE INDEX STATISTICS
# ==========================================

st.subheader("Database Index Statistics")

total_students = db.get_total_students()

tree = st.session_state.btree

total_indexed_keys = tree.count_keys()

total_nodes = tree.count_nodes()

tree_height = tree.get_height()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Students",
    total_students
)

col2.metric(
    "Indexed Student IDs",
    total_indexed_keys
)

col3.metric(
    "B-Tree Nodes",
    total_nodes
)

col4.metric(
    "B-Tree Height",
    tree_height
)

if total_students == total_indexed_keys and tree.validate():

    st.success("Database and B-Tree index are synchronized!")

else:

    st.warning("Database and B-Tree index are not synchronized!")




    st.title("Database Information")

    st.write("Database Technology: SQLite")

    st.write("Database File: student.db")

    st.write("Table Name: students")

    st.write("Primary Key: student_id")

    st.write("Index Structure: B-Tree (to be implemented)")

    st.markdown("---")

    st.subheader("Database Records")

    records = db.get_all_students()

    st.metric("Total Student Records", len(records))

    if records:
        st.dataframe(
            pd.DataFrame(records),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("The database is currently empty.")


# ==========================================
# B-TREE VISUALIZER
# ==========================================

if st.button("Rebuild Index From Database"):

    st.session_state.btree = BTree(t=2)

    for student_id in db.get_all_student_ids():

        st.session_state.btree.insert(student_id)

    st.session_state.btree_highlight = None

    st.success("B-Tree index rebuilt from SQLite!")

    # ----------------------------------
    # LOAD SAMPLE DATA
    # ----------------------------------

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Load Demo Values", use_container_width=True):

            sample_values = [
                10, 20, 5, 6, 12, 30, 7, 17
            ]

            for value in sample_values:
                tree.insert(value)

            st.session_state.btree_highlight = None

            st.success("Demo values loaded!")

    with col2:

        if st.button("Reset Tree", use_container_width=True):

            st.session_state.btree = BTree(t=2)

            st.session_state.btree_highlight = None

            st.success("B-Tree reset successfully!")

    st.markdown("---")

    # ----------------------------------
    # INSERT OPERATION
    # ----------------------------------

    st.subheader("Insert Key")

    with st.form("btree_insert_form"):

        insert_key = st.number_input(
            "Enter key to insert",
            step=1,
            value=40
        )

        insert_button = st.form_submit_button(
            "Insert Key"
        )

        if insert_button:

            result = tree.insert(int(insert_key))

            if result:

                st.session_state.btree_highlight = int(insert_key)

                st.success(
                    f"Key {int(insert_key)} inserted successfully!"
                )

            else:

                st.error("Duplicate key! Insertion rejected.")

    # ----------------------------------
    # SEARCH OPERATION
    # ----------------------------------

    st.subheader("Search Key")

    with st.form("btree_search_form"):

        search_key = st.number_input(
            "Enter key to search",
            step=1,
            value=10
        )

        search_button = st.form_submit_button(
            "Search Key"
        )

        if search_button:

            result = tree.search(int(search_key))

            if result:

                st.session_state.btree_highlight = int(search_key)

                st.success(
                    f"Key {int(search_key)} found in B-Tree!"
                )

            else:

                st.session_state.btree_highlight = None

                st.error(
                    f"Key {int(search_key)} not found!"
                )

    # ----------------------------------
    # DELETE OPERATION
    # ----------------------------------

    st.subheader("Delete Key")

    with st.form("btree_delete_form"):

        delete_key = st.number_input(
            "Enter key to delete",
            step=1,
            value=10
        )

        delete_button = st.form_submit_button(
            "Delete Key"
        )

        if delete_button:

            result = tree.delete(int(delete_key))

            if result:

                st.session_state.btree_highlight = None

                st.success(
                    f"Key {int(delete_key)} deleted successfully!"
                )

            else:

                st.error(
                    f"Key {int(delete_key)} does not exist!"
                )

    # ----------------------------------
    # B-TREE VISUALIZATION
    # ----------------------------------

    st.markdown("---")

    st.subheader("Current B-Tree Structure")

    graph = create_btree_graph(
        tree,
        st.session_state.btree_highlight
    )

    st.graphviz_chart(
        graph,
        use_container_width=True
    )

    # ----------------------------------
    # TREE STATISTICS
    # ----------------------------------

    st.subheader("B-Tree Statistics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Keys",
        tree.count_keys()
    )

    col2.metric(
        "Total Nodes",
        tree.count_nodes()
    )

    col3.metric(
        "Tree Height",
        tree.get_height()
    )

    col4.metric(
        "Minimum Degree",
        tree.t
    )

    # ----------------------------------
    # SORTED KEYS
    # ----------------------------------

    st.subheader("Sorted B-Tree Keys")

    st.write(tree.traverse())

    # ----------------------------------
    # VALIDATION
    # ----------------------------------

    if tree.validate():

        st.success("B-Tree properties are valid!")

    else:

        st.error("B-Tree validation failed!")
