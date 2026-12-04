public class Q03RangeSum {
    static class NumArray {
        private final int[] prefix;
        NumArray(int[] nums) {
            prefix = new int[nums.length + 1];
            for (int i = 0; i < nums.length; i++) prefix[i + 1] = prefix[i] + nums[i];
        }
        int sumRange(int left, int right) {
            return prefix[right + 1] - prefix[left];
        }
    }
    public static void main(String[] a) {
        NumArray n = new NumArray(new int[]{-2, 0, 3, -5, 2, -1});
        assert n.sumRange(0, 2) == 1;
        assert n.sumRange(2, 5) == -1;
        assert n.sumRange(0, 5) == -3;
        System.out.println("03 java ok");
    }
}
