import java.util.*;

class Solution {
    int mySqrt(int x) {
        long lo = 0, hi = x;
        while (lo < hi) {
            long mid = (lo + hi + 1) / 2;
            if (mid * mid <= x) lo = mid;
            else hi = mid - 1;
        }
        return (int) lo;
    }
}

public class Q72Sqrt {
    static int run(int x) { return new Solution().mySqrt(x); }
    public static void main(String[] args) {
        assert run(4) == 2;
        assert run(8) == 2;
        assert run(0) == 0;
        assert run(1) == 1;
        assert run(2147483647) == 46340;
        System.out.println("Q72 ok");
    }
}
