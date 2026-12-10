class Node:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def lowest_common_ancestor(root, p, q):
    # returns p or q when it meets one of them; the first node where both sides report a hit wins
    if root is None or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root  # p and q sit in different subtrees, so this node is the meeting point
    return left or right


n4, n7 = Node(4), Node(7)
n2 = Node(2, n7, n4)
n5 = Node(5, Node(6), n2)
n1 = Node(1, Node(0), Node(8))
root = Node(3, n5, n1)
assert lowest_common_ancestor(root, n5, n1).val == 3
assert lowest_common_ancestor(root, n5, n4).val == 5
assert lowest_common_ancestor(root, n4, n1).val == 3
print("29 python ok")
