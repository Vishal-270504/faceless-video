public class Q18JumpGame {
    static boolean canJump(int[] nums) {
        int reach = 0; // the farthest index we know we can stand on
        for (int i = 0; i < nums.length; i++) {
            if (i > reach) return false; // we are stuck before this index
            reach = Math.max(reach, i + nums[i]);
        }
        return true;
    }

    public static void main(String[] a) {
        assert canJump(new int[]{2, 3, 1, 1, 4});
        assert !canJump(new int[]{3, 2, 1, 0, 4});
        assert canJump(new int[]{0});
        assert canJump(new int[]{2, 0, 0});
        System.out.println("18 java ok");
    }
}
