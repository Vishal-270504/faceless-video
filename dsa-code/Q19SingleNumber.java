public class Q19SingleNumber {
    static int singleNumber(int[] nums) {
        int ans = 0;
        for (int x : nums) ans ^= x; // equal numbers cancel to 0, so only the single one is left
        return ans;
    }

    public static void main(String[] a) {
        assert singleNumber(new int[]{2, 2, 1}) == 1;
        assert singleNumber(new int[]{4, 1, 2, 1, 2}) == 4;
        assert singleNumber(new int[]{7}) == 7;
        System.out.println("19 java ok");
    }
}
