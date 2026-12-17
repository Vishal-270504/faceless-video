public class Q42HouseRobber {
    // take = best total if this house is robbed, skip = best total if it is not
    static int rob(int[] nums) {
        int take = 0;
        int skip = 0;
        for (int x : nums) {
            int newTake = skip + x;
            skip = Math.max(skip, take);
            take = newTake;
        }
        return Math.max(take, skip);
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        check(rob(new int[]{1, 2, 3, 1}) == 4, "42a");  // 1 + 3
        check(rob(new int[]{2, 7, 9, 3, 1}) == 12, "42b");  // 2 + 9 + 1
        check(rob(new int[]{2, 1}) == 2, "42c");
        System.out.println("42 java ok");
    }
}
