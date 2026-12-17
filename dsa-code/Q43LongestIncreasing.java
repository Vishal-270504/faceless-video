import java.util.Arrays;

public class Q43LongestIncreasing {
    // dp[i] = length of the longest increasing run that ends at nums[i]
    static int lengthOfLIS(int[] nums) {
        if (nums.length == 0) return 0;
        int[] dp = new int[nums.length];
        Arrays.fill(dp, 1);
        for (int i = 0; i < nums.length; i++) {
            for (int j = 0; j < i; j++) {
                if (nums[j] < nums[i]) dp[i] = Math.max(dp[i], dp[j] + 1);
            }
        }
        return Arrays.stream(dp).max().getAsInt();
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        check(lengthOfLIS(new int[]{10, 9, 2, 5, 3, 7, 101, 18}) == 4, "43a");  // 2, 3, 7, 18
        check(lengthOfLIS(new int[]{0, 1, 0, 3, 2, 3}) == 4, "43b");
        check(lengthOfLIS(new int[]{7, 7, 7}) == 1, "43c");  // equal values do not count
        System.out.println("43 java ok");
    }
}
