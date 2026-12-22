import java.util.*;

class Solution {
    public int removeDuplicates(int[] nums) {
        int w = 1;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] != nums[w - 1]) {
                nums[w] = nums[i];
                w++;
            }
        }
        return w;
    }
}

public class Q61RemoveDuplicates {
    static int[] run(int[] a, int k) {
        assert new Solution().removeDuplicates(a) == k;
        return Arrays.copyOf(a, k);
    }
    public static void main(String[] args) {
        assert Arrays.equals(run(new int[]{1, 1, 2, 2, 3}, 3), new int[]{1, 2, 3});
        assert Arrays.equals(run(new int[]{0, 0, 1, 1, 1, 2, 2, 3, 3, 4}, 5), new int[]{0, 1, 2, 3, 4});
        assert Arrays.equals(run(new int[]{7}, 1), new int[]{7});
        assert Arrays.equals(run(new int[]{2, 2, 2}, 1), new int[]{2});
        System.out.println("Q61 ok");
    }
}
