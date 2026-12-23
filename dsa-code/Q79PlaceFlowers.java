import java.util.*;

class Solution {
    boolean canPlaceFlowers(int[] f, int n) {
        for (int i = 0; i < f.length; i++) {
            int p = i > 0 ? f[i - 1] : 0;
            int q = i < f.length - 1 ? f[i + 1] : 0;
            if (f[i] + p + q == 0) {
                f[i] = 1;
                n--;
            }
        }
        return n <= 0;
    }
}

public class Q79PlaceFlowers {
    static boolean run(int n, int... f) { return new Solution().canPlaceFlowers(f, n); }
    public static void main(String[] args) {
        assert run(1, 1, 0, 0, 0, 1);
        assert !run(2, 1, 0, 0, 0, 1);
        assert run(1, 0);
        assert run(0, 1);
        assert !run(2, 1, 0, 0, 0, 0, 1);
        assert run(2, 0, 0, 0, 0, 0);
        System.out.println("Q79 ok");
    }
}
