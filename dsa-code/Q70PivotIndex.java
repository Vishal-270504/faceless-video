class Solution {
    public int pivotIndex(int[] nums) {
        int total = 0, left = 0;
        for (int x : nums) total += x;
        for (int i = 0; i < nums.length; i++) {
            if (left == total - left - nums[i])
                return i;
            left += nums[i];
        }
        return -1;
    }
}

public class Q70PivotIndex {
    static int f(int... a) { return new Solution().pivotIndex(a); }
    public static void main(String[] args) {
        assert f(1, 7, 3, 6, 5, 6) == 3;
        assert f(1, 2, 3) == -1;
        assert f(2, 1, -1) == 0;
        assert f(1) == 0;
        assert f(-1, -1, 0, 1, 1, 0) == 5;
        System.out.println("Q70 ok");
    }
}
