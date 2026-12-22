import java.util.*;

class Solution {
    public void rotate(int[] nums, int k) {
        k %= nums.length;
        rev(nums, 0, nums.length - 1);
        rev(nums, 0, k - 1);
        rev(nums, k, nums.length - 1);
    }
    void rev(int[] a, int i, int j) {
        while (i < j) {
            int t = a[i]; a[i++] = a[j]; a[j--] = t;
        }
    }
}

public class Q55RotateArray {
    static int[] run(int[] a, int k) { new Solution().rotate(a, k); return a; }
    public static void main(String[] args) {
        assert Arrays.equals(run(new int[]{1, 2, 3, 4, 5, 6, 7}, 3), new int[]{5, 6, 7, 1, 2, 3, 4});
        assert Arrays.equals(run(new int[]{-1, -100, 3, 99}, 2), new int[]{3, 99, -1, -100});
        assert Arrays.equals(run(new int[]{1, 2}, 3), new int[]{2, 1});
        assert Arrays.equals(run(new int[]{1}, 0), new int[]{1});
        System.out.println("Q55 ok");
    }
}
