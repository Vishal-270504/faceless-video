public class Q06BinarySearch {
    static int search(int[] nums, int target) {
        int left = 0, right = nums.length - 1;
        while (left <= right) {
            int mid = left + (right - left) / 2;
            if (nums[mid] == target) return mid;
            if (nums[mid] < target) left = mid + 1;
            else right = mid - 1;
        }
        return -1;
    }
    public static void main(String[] a) {
        int[] n = {-1, 0, 3, 5, 9, 12};
        assert search(n, 9) == 4;
        assert search(n, 2) == -1;
        assert search(new int[]{5}, 5) == 0;
        System.out.println("06 java ok");
    }
}
