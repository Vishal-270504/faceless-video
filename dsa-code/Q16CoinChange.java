import java.util.*;

public class Q16CoinChange {
    static int coinChange(int[] coins, int amount) {
        int inf = amount + 1; // more coins than any real answer, so it means "not reachable"
        int[] dp = new int[amount + 1]; // dp[a] = fewest coins that make a
        Arrays.fill(dp, inf);
        dp[0] = 0;
        for (int a = 1; a <= amount; a++) {
            for (int c : coins) {
                if (c <= a) dp[a] = Math.min(dp[a], dp[a - c] + 1);
            }
        }
        return dp[amount] <= amount ? dp[amount] : -1;
    }

    public static void main(String[] args) {
        assert coinChange(new int[]{1, 2, 5}, 11) == 3;
        assert coinChange(new int[]{2}, 3) == -1;
        assert coinChange(new int[]{1}, 0) == 0;
        assert coinChange(new int[]{186, 419, 83, 408}, 6249) == 20;
        System.out.println("16 java ok");
    }
}
