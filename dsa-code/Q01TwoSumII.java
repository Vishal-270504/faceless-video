import java.util.*;

public class Q01TwoSumII {
    static int[] twoSum(int[] numbers, int target) {
        int left = 0, right = numbers.length - 1;
        while (left < right) {
            int sum = numbers[left] + numbers[right];
            if (sum == target) return new int[]{left + 1, right + 1};
            if (sum < target) left++;
            else right--;
        }
        return new int[]{};
    }
    public static void main(String[] a) {
        assert Arrays.equals(twoSum(new int[]{2, 7, 11, 15}, 9), new int[]{1, 2});
        assert Arrays.equals(twoSum(new int[]{2, 3, 4}, 6), new int[]{1, 3});
        assert Arrays.equals(twoSum(new int[]{-1, 0}, -1), new int[]{1, 2});
        System.out.println("01 java ok");
    }
}
