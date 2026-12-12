
from btree import BTree


# Create B-Tree with minimum degree 2
tree = BTree(t=2)


# --------------------------------
# TEST 1: INSERTION
# --------------------------------

print("\n========== INSERTION TEST ==========")

values = [10, 20, 5, 6, 12, 30, 7, 17]

for value in values:

    result = tree.insert(value)

    print("Inserted:", value, "| Success:", result)

    assert tree.validate(), "B-Tree property violated!"

print("\nSorted B-Tree:", tree.traverse())


# --------------------------------
# TEST 2: SEARCHING
# --------------------------------

print("\n========== SEARCH TEST ==========")

search_key = 12

result = tree.search(search_key)

if result:
    print(search_key, "found in B-Tree")
else:
    print(search_key, "not found")

assert result is not None

# Search for missing key
assert tree.search(99) is None

print("Missing key 99 correctly not found.")


# --------------------------------
# TEST 3: DUPLICATE INSERTION
# --------------------------------

print("\n========== DUPLICATE TEST ==========")

result = tree.insert(12)

print("Duplicate insertion:", result)

assert result is False


# --------------------------------
# TEST 4: DELETION
# --------------------------------

print("\n========== DELETION TEST ==========")

delete_values = [6, 13, 7, 4, 2, 16, 12, 10, 20, 5, 17, 30]

for value in delete_values:

    result = tree.delete(value)

    print("Deleted:", value, "| Success:", result)

    assert tree.validate(), "B-Tree property violated after deletion!"

    print("Current Tree:", tree.traverse())


# --------------------------------
# TEST 5: FINAL STATISTICS
# --------------------------------

print("\n========== TREE STATISTICS ==========")

print("Total Keys:", tree.count_keys())
print("Total Nodes:", tree.count_nodes())
print("Tree Height:", tree.get_height())

print("B-Tree Valid:", tree.validate())


# --------------------------------
# FINAL VERIFICATION
# --------------------------------

assert tree.count_keys() == 0
assert tree.validate()

print("\nALL B-TREE TESTS PASSED SUCCESSFULLY!")
