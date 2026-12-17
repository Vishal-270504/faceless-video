public class Q50ValidateBst {
    static class TreeNode {
        int val;
        TreeNode left, right;

        TreeNode(int val, TreeNode left, TreeNode right) {
            this.val = val;
            this.left = left;
            this.right = right;
        }
    }

    // every node must sit strictly inside a range: the left subtree is below it, the right above it
    static boolean isValidBst(TreeNode root) {
        return check(root, Long.MIN_VALUE, Long.MAX_VALUE);
    }

    static boolean check(TreeNode node, long low, long high) {
        if (node == null) return true;
        if (!(low < node.val && node.val < high)) return false;
        return check(node.left, low, node.val) && check(node.right, node.val, high);
    }

    static void checkThat(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        TreeNode good = new TreeNode(2, new TreeNode(1, null, null), new TreeNode(3, null, null));
        // 6 is bigger than its parent 4, so it looks fine locally, but it sits in the left subtree of 5, so it must be below 5
        TreeNode bad = new TreeNode(5, new TreeNode(4, null, new TreeNode(6, null, null)),
                new TreeNode(7, null, null));
        checkThat(isValidBst(good), "50a");
        checkThat(!isValidBst(bad), "50b");
        System.out.println("50 java ok");
    }
}
