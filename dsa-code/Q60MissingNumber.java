import java.util.*;

class Solution {
    public int missingNumber(int[] nums) {
        int n = nums.length;
        int expected = n * (n + 1) / 2;
        int actual = 0;
        for (int x : nums) actual += x;
        return expected - actual;
    }
}

public class Q60MissingNumber {
    public static void main(String[] args) {
        Solution s = new Solution();
        assert s.missingNumber(new int[]{3, 0, 1}) == 2;
        assert s.missingNumber(new int[]{0, 1}) == 2;
        assert s.missingNumber(new int[]{9, 6, 4, 2, 3, 5, 7, 0, 1}) == 8;
        assert s.missingNumber(new int[]{0}) == 1;
        System.out.println("Q60 ok");
    }
}
