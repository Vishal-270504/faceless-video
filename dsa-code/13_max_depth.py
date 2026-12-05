class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_depth(root):
    if root is None:
        return 0
    # the depth of a tree is one more than the deeper of its two subtrees
    return 1 + max(max_depth(root.left), max_depth(root.right))

tree = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
assert max_depth(tree) == 3
assert max_depth(None) == 0
assert max_depth(TreeNode(1, TreeNode(2))) == 2
print("13 python ok")
