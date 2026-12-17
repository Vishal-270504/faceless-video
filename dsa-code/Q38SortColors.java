import java.util.Arrays;

public class Q38SortColors {
    // three zones: 0s left of lo, 1s between lo and i, unknown from i to hi, 2s right of hi
    static void sortColors(int[] nums) {
        int lo = 0, i = 0, hi = nums.length - 1;
        while (i <= hi) {
            if (nums[i] == 0) {
                swap(nums, lo, i);
                lo++;
                i++;
            } else if (nums[i] == 2) {
                swap(nums, i, hi);  // do not move i: the swapped value is still unknown
                hi--;
            } else {
                i++;
            }
        }
    }

    static void swap(int[] a, int i, int j) {
        int t = a[i];
        a[i] = a[j];
        a[j] = t;
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        int[] a = {2, 0, 2, 1, 1, 0};
        sortColors(a);
        check(Arrays.equals(a, new int[]{0, 0, 1, 1, 2, 2}), "38a");
        int[] b = {2, 0, 1};
        sortColors(b);
        check(Arrays.equals(b, new int[]{0, 1, 2}), "38b");
        System.out.println("38 java ok");
    }
}
