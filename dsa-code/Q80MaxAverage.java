import java.util.*;

class Solution {
    double findMaxAverage(int[] a, int k) {
        int sum = 0;
        for (int i = 0; i < k; i++) sum += a[i];
        int best = sum;
        for (int i = k; i < a.length; i++) {
            sum += a[i] - a[i - k];
            best = Math.max(best, sum);
        }
        return (double) best / k;
    }
}

public class Q80MaxAverage {
    static double run(int k, int... a) { return new Solution().findMaxAverage(a, k); }
    public static void main(String[] args) {
        assert run(4, 1, 12, -5, -6, 50, 3) == 12.75;
        assert run(1, 5) == 5.0;
        assert run(2, -1, -2, -3) == -1.5;
        System.out.println("Q80 ok");
    }
}
