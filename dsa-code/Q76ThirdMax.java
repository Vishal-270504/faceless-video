import java.util.*;

class Solution {
    int thirdMax(int[] nums) {
        long a = Long.MIN_VALUE, b = a, c = a;
        for (int x : nums) {
            if (x == a || x == b || x == c)
                continue;
            if (x > a) { c = b; b = a; a = x; }
            else if (x > b) { c = b; b = x; }
            else if (x > c) c = x;
        }
        return (int) (c == Long.MIN_VALUE ? a : c);
    }
}

public class Q76ThirdMax {
    static int run(int... a) { return new Solution().thirdMax(a); }
    public static void main(String[] args) {
        assert run(3, 2, 1) == 1;
        assert run(1, 2) == 2;
        assert run(2, 2, 3, 1) == 1;
        assert run(1, 1, 2) == 2;
        assert run(1, 2, Integer.MIN_VALUE) == Integer.MIN_VALUE;
        System.out.println("Q76 ok");
    }
}
