# Binary search tree (BST)
# Smaller values go to the left, bigger values go to the right.
# insert, search: O(log n) if the tree is balanced, O(n) if it is not
# in-order walk gives the values back sorted: O(n)


# without a tree: check every score one by one
def naive_search(scores, target):
    steps = 0
    for score in scores:
        steps += 1
        if score == target:
            return True, steps
    return False, steps


# with a tree
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, value):
        node = TreeNode(value)
        if self.root is None:
            self.root = node
            self.size += 1
            return

        current = self.root
        while True:
            if value < current.value:
                if current.left is None:
                    current.left = node
                    break
                current = current.left
            elif value > current.value:
                if current.right is None:
                    current.right = node
                    break
                current = current.right
            else:
                return  # already in the tree, no duplicates

        self.size += 1

    # each step skips half of what is left (when the tree is balanced)
    def search(self, value):
        current = self.root
        steps = 0
        while current is not None:
            steps += 1
            if value == current.value:
                return True, steps
            elif value < current.value:
                current = current.left
            else:
                current = current.right
        return False, steps

    def in_order(self):
        result = []
        self.walk(self.root, result)
        return result

    # left, then me, then right
    def walk(self, node, result):
        if node is None:
            return
        self.walk(node.left, result)
        result.append(node.value)
        self.walk(node.right, result)

    # number of levels from the root to the deepest node
    def height(self):
        return self.count_levels(self.root)

    def count_levels(self, node):
        if node is None:
            return 0
        return 1 + max(self.count_levels(node.left), self.count_levels(node.right))


def demo():
    scores = [50, 30, 70, 20, 40, 60, 80, 35, 65]

    print("--- Without tree ---")
    found, steps = naive_search(scores, 65)
    print(f"Found 65? {found} after {steps} steps")

    print("\n--- With tree ---")
    tree = BinarySearchTree()
    for score in scores:
        tree.insert(score)
    found, steps = tree.search(65)
    print(f"Found 65? {found} after {steps} steps")
    print("Sorted:", tree.in_order())
    print("Height:", tree.height())

    print("\n--- Watch out: inserting sorted data ---")
    line_tree = BinarySearchTree()
    for score in sorted(scores):
        line_tree.insert(score)
    found, steps = line_tree.search(80)
    print(f"Height: {line_tree.height()} (it became a line, like a linked list)")
    print(f"Found 80? {found} after {steps} steps, so search is now O(n)")


if __name__ == "__main__":
    demo()
