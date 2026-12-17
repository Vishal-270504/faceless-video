public class Q31BestTimeBuySell {
    // one pass: track the lowest price so far; each day, ask "what if I sold today?"
    static int maxProfit(int[] prices) {
        int best = 0;
        int low = prices[0];
        for (int i = 1; i < prices.length; i++) {
            best = Math.max(best, prices[i] - low);
            low = Math.min(low, prices[i]);
        }
        return best;
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        check(maxProfit(new int[]{7, 1, 5, 3, 6, 4}) == 5, "31a");
        check(maxProfit(new int[]{7, 6, 4, 3, 1}) == 0, "31b");
        System.out.println("31 java ok");
    }
}
