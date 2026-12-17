import java.util.HashMap;
import java.util.Map;

public class Q35SubarraySumK {
    // prefix sum: a subarray sums to k if an earlier prefix equals total - k
    static int subarraySum(int[] nums, int k) {
        Map<Integer, Integer> seen = new HashMap<>();  // prefix value -> how many times seen
        seen.put(0, 1);
        int total = 0;
        int count = 0;
        for (int x : nums) {
            total += x;
            count += seen.getOrDefault(total - k, 0);
            seen.merge(total, 1, Integer::sum);
        }
        return count;
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        check(subarraySum(new int[]{1, 1, 1}, 2) == 2, "35a");
        check(subarraySum(new int[]{1, 2, 3}, 3) == 2, "35b");
        check(subarraySum(new int[]{1, -1, 0}, 0) == 3, "35c");
        System.out.println("35 java ok");
    }
}
