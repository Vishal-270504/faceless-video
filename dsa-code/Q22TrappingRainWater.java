public class Q22TrappingRainWater {
    static int trap(int[] h) {
        int l = 0, r = h.length - 1, leftMax = 0, rightMax = 0, water = 0;
        while (l < r) {
            // the lower side decides: its max on the other side is already at least as high
            if (h[l] < h[r]) {
                leftMax = Math.max(leftMax, h[l]);
                water += leftMax - h[l];
                l++;
            } else {
                rightMax = Math.max(rightMax, h[r]);
                water += rightMax - h[r];
                r--;
            }
        }
        return water;
    }

    static void check(boolean ok, String msg) {
        if (!ok) throw new AssertionError(msg);
    }

    public static void main(String[] args) {
        check(trap(new int[]{0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1}) == 6, "case 1");
        check(trap(new int[]{4, 2, 0, 3, 2, 5}) == 9, "case 2");
        check(trap(new int[]{}) == 0, "empty");
        check(trap(new int[]{3, 0, 2}) == 2, "case 4");
        System.out.println("22 java ok");
    }
}
