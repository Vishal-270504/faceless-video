import java.util.*;

class Solution {
    public int maxArea(int[] h) {
        int l = 0, r = h.length - 1, best = 0;
        while (l < r) {
            int w = r - l;
            int area = w * Math.min(h[l], h[r]);
            best = Math.max(best, area);
            if (h[l] < h[r]) l++;
            else r--;
        }
        return best;
    }
}

public class Q53ContainerWater {
    public static void main(String[] args) {
        Solution s = new Solution();
        assert s.maxArea(new int[]{1, 8, 6, 2, 5, 4, 8, 3, 7}) == 49;
        assert s.maxArea(new int[]{1, 1}) == 1;
        assert s.maxArea(new int[]{4, 3, 2, 1, 4}) == 16;
        System.out.println("Q53 ok");
    }
}
