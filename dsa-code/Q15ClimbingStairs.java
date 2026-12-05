public class Q15ClimbingStairs {
    static int climbStairs(int n) {
        // ways(n) = ways(n-1) + ways(n-2); keep only the last two values
        int a = 1, b = 1; // ways for 0 and 1 stairs (b is the answer for the current step)
        for (int i = 1; i < n; i++) {
            int next = a + b;
            a = b;
            b = next;
        }
        return b;
    }

    public static void main(String[] args) {
        assert climbStairs(1) == 1;
        assert climbStairs(2) == 2;
        assert climbStairs(3) == 3;
        assert climbStairs(5) == 8;
        assert climbStairs(10) == 89;
        System.out.println("15 java ok");
    }
}
