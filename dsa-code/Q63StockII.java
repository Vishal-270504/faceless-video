class Solution {
    public int maxProfit(int[] prices) {
        int profit = 0;
        for (int i = 1; i < prices.length; i++) {
            if (prices[i] > prices[i - 1]) {
                profit += prices[i] - prices[i - 1];
            }
        }
        return profit;
    }
}

public class Q63StockII {
    static int run(int... p) { return new Solution().maxProfit(p); }
    public static void main(String[] args) {
        assert run(7, 1, 5, 3, 6, 4) == 7;
        assert run(1, 2, 3, 4, 5) == 4;
        assert run(7, 6, 4, 3, 1) == 0;
        assert run(5) == 0;
        System.out.println("Q63 ok");
    }
}
