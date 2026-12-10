public class Q28MaxSubarray {
    static int maxSubarray(int[] nums) {
        int best = nums[0], cur = nums[0];
        for (int i = 1; i < nums.length; i++) {
            cur = Math.max(nums[i], cur + nums[i]); // start fresh at this value, or extend the run
            best = Math.max(best, cur);
        }
        return best;
    }

    static void check(boolean ok, String msg) {
        if (!ok) throw new AssertionError(msg);
    }

    public static void main(String[] args) {
        check(maxSubarray(new int[]{-2, 1, -3, 4, -1, 2, 1, -5, 4}) == 6, "case 1");
        check(maxSubarray(new int[]{1}) == 1, "single");
        check(maxSubarray(new int[]{5, 4, -1, 7, 8}) == 23, "case 3");
        check(maxSubarray(new int[]{-3, -1, -2}) == -1, "all negative");
        System.out.println("28 java ok");
    }
}
