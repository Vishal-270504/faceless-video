import java.util.*;

class Solution {
    int searchInsert(int[] nums, int target) {
        int lo = 0, hi = nums.length;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (nums[mid] < target) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}

public class Q71SearchInsert {
    static int run(int[] a, int t) { return new Solution().searchInsert(a, t); }
    public static void main(String[] args) {
        int[] a = {1, 3, 5, 6};
        assert run(a, 5) == 2;
        assert run(a, 2) == 1;
        assert run(a, 7) == 4;
        assert run(a, 0) == 0;
        assert run(new int[]{1}, 1) == 0;
        System.out.println("Q71 ok");
    }
}
