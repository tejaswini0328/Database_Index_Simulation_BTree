
# ==========================================
# DATABASE INDEX SIMULATION USING B-TREE
# B-Tree Implementation
# Minimum Degree = 2
# ==========================================


class BTreeNode:

    def __init__(self, t, leaf=False):
        self.t = t
        self.leaf = leaf
        self.keys = []
        self.children = []

    # --------------------------------------
    # SEARCH OPERATION
    # --------------------------------------

    def search(self, key):

        i = 0

        while i < len(self.keys) and key > self.keys[i]:
            i += 1

        if i < len(self.keys) and self.keys[i] == key:
            return self, i

        if self.leaf:
            return None

        return self.children[i].search(key)

    # --------------------------------------
    # TREE TRAVERSAL
    # --------------------------------------

    def traverse(self, result):

        i = 0

        for i in range(len(self.keys)):

            if not self.leaf:
                self.children[i].traverse(result)

            result.append(self.keys[i])

        if not self.leaf:
            self.children[len(self.keys)].traverse(result)

    # --------------------------------------
    # SPLIT FULL CHILD
    # --------------------------------------

    def split_child(self, i, child):

        t = self.t

        new_child = BTreeNode(t, child.leaf)

        # Move the upper half of keys
        new_child.keys = child.keys[t:]

        # Move the upper half of children
        if not child.leaf:
            new_child.children = child.children[t:]

        # Keep the lower half
        middle_key = child.keys[t - 1]
        child.keys = child.keys[:t - 1]

        if not child.leaf:
            child.children = child.children[:t]

        # Add new child to parent
        self.children.insert(i + 1, new_child)

        # Promote middle key
        self.keys.insert(i, middle_key)

    # --------------------------------------
    # INSERT INTO NON-FULL NODE
    # --------------------------------------

    def insert_non_full(self, key):

        i = len(self.keys) - 1

        if self.leaf:

            self.keys.append(None)

            while i >= 0 and key < self.keys[i]:
                self.keys[i + 1] = self.keys[i]
                i -= 1

            self.keys[i + 1] = key

        else:

            while i >= 0 and key < self.keys[i]:
                i -= 1

            i += 1

            if len(self.children[i].keys) == 2 * self.t - 1:

                self.split_child(i, self.children[i])

                if key > self.keys[i]:
                    i += 1

            self.children[i].insert_non_full(key)

    # ======================================
    # DELETION OPERATIONS
    # ======================================

    # Find the position of a key

    def find_key(self, key):

        idx = 0

        while idx < len(self.keys) and self.keys[idx] < key:
            idx += 1

        return idx

    # Remove key from leaf

    def remove_from_leaf(self, idx):

        self.keys.pop(idx)

    # Get predecessor

    def get_predecessor(self, idx):

        current = self.children[idx]

        while not current.leaf:
            current = current.children[-1]

        return current.keys[-1]

    # Get successor

    def get_successor(self, idx):

        current = self.children[idx + 1]

        while not current.leaf:
            current = current.children[0]

        return current.keys[0]

    # Remove key from internal node

    def remove_from_non_leaf(self, idx):

        key = self.keys[idx]
        t = self.t

        if len(self.children[idx].keys) >= t:

            predecessor = self.get_predecessor(idx)

            self.keys[idx] = predecessor

            self.children[idx].remove(predecessor)

        elif len(self.children[idx + 1].keys) >= t:

            successor = self.get_successor(idx)

            self.keys[idx] = successor

            self.children[idx + 1].remove(successor)

        else:

            self.merge(idx)

            self.children[idx].remove(key)

    # Borrow a key from previous sibling

    def borrow_from_prev(self, idx):

        child = self.children[idx]
        sibling = self.children[idx - 1]

        child.keys.insert(0, self.keys[idx - 1])

        if not child.leaf:
            child.children.insert(
                0, sibling.children.pop()
            )

        self.keys[idx - 1] = sibling.keys.pop()

    # Borrow a key from next sibling

    def borrow_from_next(self, idx):

        child = self.children[idx]
        sibling = self.children[idx + 1]

        child.keys.append(self.keys[idx])

        if not child.leaf:
            child.children.append(
                sibling.children.pop(0)
            )

        self.keys[idx] = sibling.keys.pop(0)

    # Merge two sibling nodes

    def merge(self, idx):

        child = self.children[idx]
        sibling = self.children[idx + 1]

        child.keys.append(self.keys.pop(idx))
        child.keys.extend(sibling.keys)

        if not child.leaf:
            child.children.extend(sibling.children)

        self.children.pop(idx + 1)

    # Fill a child that has minimum keys

    def fill(self, idx):

        t = self.t

        if idx != 0 and len(self.children[idx - 1].keys) >= t:
            self.borrow_from_prev(idx)

        elif (
            idx != len(self.children) - 1
            and len(self.children[idx + 1].keys) >= t
        ):
            self.borrow_from_next(idx)

        else:

            if idx != len(self.children) - 1:
                self.merge(idx)
            else:
                self.merge(idx - 1)

    # Main node deletion function

    def remove(self, key):

        idx = self.find_key(key)

        if idx < len(self.keys) and self.keys[idx] == key:

            if self.leaf:
                self.remove_from_leaf(idx)

            else:
                self.remove_from_non_leaf(idx)

        else:

            if self.leaf:
                return

            flag = (idx == len(self.keys))

            if len(self.children[idx].keys) < self.t:
                self.fill(idx)

            if flag and idx > len(self.keys):
                self.children[idx - 1].remove(key)

            else:
                self.children[idx].remove(key)


# ==========================================
# MAIN B-TREE CLASS
# ==========================================


class BTree:

    def __init__(self, t=2):

        if t < 2:
            raise ValueError("Minimum degree must be at least 2")

        self.t = t
        self.root = BTreeNode(t, True)

    # --------------------------------------
    # SEARCH
    # --------------------------------------

    def search(self, key):

        return self.root.search(key)

    # --------------------------------------
    # INSERTION
    # --------------------------------------

    def insert(self, key):

        # Reject duplicate keys
        if self.search(key) is not None:
            return False

        root = self.root

        # If root is full
        if len(root.keys) == 2 * self.t - 1:

            new_root = BTreeNode(self.t, False)

            new_root.children.append(root)

            new_root.split_child(0, root)

            self.root = new_root

            new_root.insert_non_full(key)

        else:

            root.insert_non_full(key)

        return True

    # --------------------------------------
    # DELETION
    # --------------------------------------

    def delete(self, key):

        # Check whether key exists
        if self.search(key) is None:
            return False

        self.root.remove(key)

        # If root becomes empty
        if len(self.root.keys) == 0:

            old_root = self.root

            if old_root.leaf:
                self.root = BTreeNode(self.t, True)

            else:
                self.root = old_root.children[0]

        return True

    # --------------------------------------
    # TRAVERSAL
    # --------------------------------------

    def traverse(self):

        result = []

        self.root.traverse(result)

        return result

    # --------------------------------------
    # TREE HEIGHT
    # --------------------------------------

    def get_height(self):

        height = 0
        current = self.root

        while not current.leaf:
            height += 1
            current = current.children[0]

        return height + 1

    # --------------------------------------
    # COUNT TOTAL NODES
    # --------------------------------------

    def count_nodes(self):

        def count(node):

            total = 1

            for child in node.children:
                total += count(child)

            return total

        return count(self.root)

    # --------------------------------------
    # COUNT TOTAL KEYS
    # --------------------------------------

    def count_keys(self):

        return len(self.traverse())

    # --------------------------------------
    # VALIDATE B-TREE PROPERTIES
    # --------------------------------------

    def validate(self):

        leaf_depths = []

        def check(node, depth, lower, upper, is_root):

            if node.keys != sorted(node.keys):
                return False

            if len(node.keys) > 2 * self.t - 1:
                return False

            if is_root:

                if not node.leaf and len(node.keys) < 1:
                    return False

            elif len(node.keys) < self.t - 1:
                return False

            for key in node.keys:

                if lower is not None and key <= lower:
                    return False

                if upper is not None and key >= upper:
                    return False

            if node.leaf:

                leaf_depths.append(depth)

                if node.children:
                    return False

                return True

            if len(node.children) != len(node.keys) + 1:
                return False

            for i, child in enumerate(node.children):

                child_lower = (
                    lower if i == 0 else node.keys[i - 1]
                )

                child_upper = (
                    upper if i == len(node.keys)
                    else node.keys[i]
                )

                if not check(
                    child,
                    depth + 1,
                    child_lower,
                    child_upper,
                    False
                ):
                    return False

            return True

        valid = check(self.root, 0, None, None, True)

        return valid and len(set(leaf_depths)) == 1
