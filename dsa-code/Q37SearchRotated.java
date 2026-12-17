public class Q37SearchRotated {
    // one half is always sorted; check whether the target lies inside that sorted half
    static int search(int[] nums, int target) {
        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = (lo + hi) / 2;
            if (nums[mid] == target) return mid;
            if (nums[lo] <= nums[mid]) {  // left half sorted
                if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
                else lo = mid + 1;
            } else {  // right half sorted
                if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return -1;
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        int[] rotated = {4, 5, 6, 7, 0, 1, 2};
        check(search(rotated, 0) == 4, "37a");
        check(search(rotated, 3) == -1, "37b");
        check(search(new int[]{1}, 0) == -1, "37c");
        check(search(new int[]{1}, 1) == 0, "37d");
        System.out.println("37 java ok");
    }
}
