import java.util.*;

class Solution {
    public int[] sortedSquares(int[] nums) {
        int n = nums.length, l = 0, r = n - 1;
        int[] res = new int[n];
        for (int k = n - 1; k >= 0; k--) {
            int a = nums[l], b = nums[r];
            res[k] = Math.max(a * a, b * b);
            if (a * a > b * b) l++; else r--;
        }
        return res;
    }
}

public class Q66SortedSquares {
    public static void main(String[] args) {
        Solution x = new Solution();
        assert Arrays.equals(x.sortedSquares(new int[]{-4, -1, 0, 3, 10}), new int[]{0, 1, 9, 16, 100});
        assert Arrays.equals(x.sortedSquares(new int[]{-7, -3, 2, 3, 11}), new int[]{4, 9, 9, 49, 121});
        assert Arrays.equals(x.sortedSquares(new int[]{-3, -2, -1}), new int[]{1, 4, 9});
        assert Arrays.equals(x.sortedSquares(new int[]{5}), new int[]{25});
        assert Arrays.equals(x.sortedSquares(new int[]{0, 0}), new int[]{0, 0});
        System.out.println("Q66 ok");
    }
}
