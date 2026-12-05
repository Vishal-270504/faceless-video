public class Q13MaxDepth {
    static class TreeNode {
        int val;
        TreeNode left, right;
        TreeNode(int v, TreeNode l, TreeNode r) { val = v; left = l; right = r; }
    }

    static int maxDepth(TreeNode root) {
        if (root == null) return 0;
        // the depth of a tree is one more than the deeper of its two subtrees
        return 1 + Math.max(maxDepth(root.left), maxDepth(root.right));
    }

    public static void main(String[] a) {
        TreeNode tree = new TreeNode(3, new TreeNode(9, null, null),
                new TreeNode(20, new TreeNode(15, null, null), new TreeNode(7, null, null)));
        assert maxDepth(tree) == 3;
        assert maxDepth(null) == 0;
        assert maxDepth(new TreeNode(1, new TreeNode(2, null, null), null)) == 2;
        System.out.println("13 java ok");
    }
}
