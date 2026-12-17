import java.util.Arrays;

public class Q41UniquePaths {
    // one row of counts: row[j] = ways to reach column j in the current row
    static int uniquePaths(int m, int n) {
        int[] row = new int[n];
        Arrays.fill(row, 1);  // the top row: one way each
        for (int r = 1; r < m; r++) {
            for (int j = 1; j < n; j++) {
                row[j] += row[j - 1];  // from above (old row[j]) plus from the left (row[j-1])
            }
        }
        return row[n - 1];
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        check(uniquePaths(3, 7) == 28, "41a");
        check(uniquePaths(3, 2) == 3, "41b");
        check(uniquePaths(1, 1) == 1, "41c");
        System.out.println("41 java ok");
    }
}
