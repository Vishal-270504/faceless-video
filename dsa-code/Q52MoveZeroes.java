import java.util.*;

class Solution {
    public void moveZeroes(int[] nums) {
        int w = 0;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] != 0) {
                int t = nums[w];
                nums[w] = nums[i];
                nums[i] = t;
                w++;
            }
        }
    }
}

public class Q52MoveZeroes {
    static int[] run(int[] a) { new Solution().moveZeroes(a); return a; }
    public static void main(String[] args) {
        assert Arrays.equals(run(new int[]{0, 1, 0, 3, 12}), new int[]{1, 3, 12, 0, 0});
        assert Arrays.equals(run(new int[]{0}), new int[]{0});
        assert Arrays.equals(run(new int[]{1, 2}), new int[]{1, 2});
        System.out.println("Q52 ok");
    }
}
