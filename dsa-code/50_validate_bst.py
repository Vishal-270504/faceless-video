class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(root):
    # every node must sit strictly inside a range: the left subtree is below it, the right above it
    def check(node, low, high):
        if node is None:
            return True
        if not (low < node.val < high):
            return False
        return check(node.left, low, node.val) and check(node.right, node.val, high)

    return check(root, float("-inf"), float("inf"))


# 6 is bigger than its parent 4, so it looks fine locally, but it sits in the left subtree of 5, so it must be below 5
bad = TreeNode(5, TreeNode(4, None, TreeNode(6)), TreeNode(7))
good = TreeNode(2, TreeNode(1), TreeNode(3))
assert is_valid_bst(good) is True
assert is_valid_bst(bad) is False
print("50 python ok")
