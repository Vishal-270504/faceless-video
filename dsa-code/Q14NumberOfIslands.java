public class Q14NumberOfIslands {
    static int numIslands(char[][] input) {
        if (input.length == 0) return 0;
        char[][] grid = new char[input.length][];
        for (int r = 0; r < input.length; r++) grid[r] = input[r].clone(); // copy, input unchanged
        int count = 0;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == '1') {
                    count++;
                    sink(grid, r, c);
                }
            }
        }
        return count;
    }

    // turn the whole connected land piece into water, one cell at a time
    static void sink(char[][] grid, int r, int c) {
        if (r < 0 || c < 0 || r >= grid.length || c >= grid[0].length || grid[r][c] != '1') return;
        grid[r][c] = '0';
        sink(grid, r + 1, c);
        sink(grid, r - 1, c);
        sink(grid, r, c + 1);
        sink(grid, r, c - 1);
    }

    public static void main(String[] a) {
        char[][] g1 = {"11110".toCharArray(), "11010".toCharArray(), "11000".toCharArray(), "00000".toCharArray()};
        char[][] g2 = {"11000".toCharArray(), "11000".toCharArray(), "00100".toCharArray(), "00011".toCharArray()};
        assert numIslands(g1) == 1;
        assert numIslands(g2) == 3;
        assert numIslands(new char[0][]) == 0;
        assert g1[0][0] == '1';
        System.out.println("14 java ok");
    }
}
