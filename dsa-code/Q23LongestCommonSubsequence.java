public class Q23LongestCommonSubsequence {
    static int lcs(String a, String b) {
        int m = a.length(), n = b.length();
        int[][] dp = new int[m + 1][n + 1]; // dp[i][j] = LCS of a[0..i) and b[0..j)
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (a.charAt(i - 1) == b.charAt(j - 1)) dp[i][j] = dp[i - 1][j - 1] + 1; // extend the match
                else dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1]); // drop one letter from either side
            }
        }
        return dp[m][n];
    }

    static void check(boolean ok, String msg) {
        if (!ok) throw new AssertionError(msg);
    }

    public static void main(String[] args) {
        check(lcs("abcde", "ace") == 3, "case 1");
        check(lcs("abc", "abc") == 3, "same");
        check(lcs("abc", "def") == 0, "none");
        check(lcs("bsbininm", "jmjkbkjkv") == 1, "case 4");
        System.out.println("23 java ok");
    }
}
