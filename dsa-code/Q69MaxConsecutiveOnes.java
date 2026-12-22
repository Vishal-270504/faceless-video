class Solution {
    public int findMaxConsecutiveOnes(int[] nums) {
        int count = 0, best = 0;
        for (int x : nums) {
            if (x == 1) count++;
            else count = 0;
            best = Math.max(best, count);
        }
        return best;
    }
}

public class Q69MaxConsecutiveOnes {
    static int f(int... a) { return new Solution().findMaxConsecutiveOnes(a); }
    public static void main(String[] args) {
        assert f(1, 1, 0, 1, 1, 1) == 3;
        assert f(1, 0, 1, 1, 0, 1) == 2;
        assert f(0, 0) == 0;
        assert f(1) == 1;
        assert f(1, 1, 1) == 3;
        System.out.println("Q69 ok");
    }
}
