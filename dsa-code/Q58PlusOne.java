import java.util.*;

class Solution {
    public int[] plusOne(int[] d) {
        for (int i = d.length - 1; i >= 0; i--) {
            if (d[i] < 9) { d[i]++; return d; }
            d[i] = 0;
        }
        int[] r = new int[d.length + 1];
        r[0] = 1;
        return r;
    }
}

public class Q58PlusOne {
    public static void main(String[] args) {
        Solution s = new Solution();
        assert Arrays.equals(s.plusOne(new int[]{1, 2, 3}), new int[]{1, 2, 4});
        assert Arrays.equals(s.plusOne(new int[]{4, 3, 2, 9}), new int[]{4, 3, 3, 0});
        assert Arrays.equals(s.plusOne(new int[]{9, 9}), new int[]{1, 0, 0});
        assert Arrays.equals(s.plusOne(new int[]{0}), new int[]{1});
        System.out.println("Q58 ok");
    }
}
