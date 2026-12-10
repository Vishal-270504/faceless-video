public class Q29LowestCommonAncestor {
    static class Node {
        int val;
        Node left, right;

        Node(int val, Node left, Node right) {
            this.val = val;
            this.left = left;
            this.right = right;
        }
    }

    static Node lca(Node root, int p, int q) {
        // returns the node holding p or q when it meets one; the first node where both sides hit wins
        if (root == null || root.val == p || root.val == q) return root;
        Node left = lca(root.left, p, q);
        Node right = lca(root.right, p, q);
        if (left != null && right != null) return root; // p and q sit in different subtrees
        return left != null ? left : right;
    }

    static void check(boolean ok, String msg) {
        if (!ok) throw new AssertionError(msg);
    }

    public static void main(String[] args) {
        Node root = new Node(3,
            new Node(5, new Node(6, null, null), new Node(2, new Node(7, null, null), new Node(4, null, null))),
            new Node(1, new Node(0, null, null), new Node(8, null, null)));
        check(lca(root, 5, 1).val == 3, "split at root");
        check(lca(root, 5, 4).val == 5, "5 is an ancestor of 4");
        check(lca(root, 4, 1).val == 3, "4 and 1");
        System.out.println("29 java ok");
    }
}
