import java.util.*;

class Solution {
    public int maxProduct(int[] nums) {
        int mx = nums[0], mn = mx, best = mx;
        for (int i = 1; i < nums.length; i++) {
            int x = nums[i];
            int a = mx * x, b = mn * x;
            mx = Math.max(x, Math.max(a, b));
            mn = Math.min(x, Math.min(a, b));
            best = Math.max(best, mx);
        }
        return best;
    }
}

public class Q56MaxProductSubarray {
    public static void main(String[] args) {
        Solution s = new Solution();
        assert s.maxProduct(new int[]{2, 3, -2, 4}) == 6;
        assert s.maxProduct(new int[]{-2, 0, -1}) == 0;
        assert s.maxProduct(new int[]{-2, 3, -4}) == 24;
        assert s.maxProduct(new int[]{-3}) == -3;
        System.out.println("Q56 ok");
    }
}
