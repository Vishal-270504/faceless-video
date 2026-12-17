import java.util.ArrayDeque;
import java.util.Deque;

public class Q45RottingOranges {
    // multi-source BFS: every rotten orange starts the queue, so the rot spreads in rounds
    static int orangesRotting(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int[][] g = new int[rows][];
        for (int r = 0; r < rows; r++) g[r] = grid[r].clone();
        Deque<int[]> queue = new ArrayDeque<>();
        int fresh = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (g[r][c] == 2) queue.add(new int[]{r, c});
                else if (g[r][c] == 1) fresh++;
            }
        }
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        int minutes = 0;
        while (!queue.isEmpty() && fresh > 0) {
            int size = queue.size();  // one round = one minute
            for (int k = 0; k < size; k++) {
                int[] cell = queue.poll();
                for (int[] d : dirs) {
                    int nr = cell[0] + d[0], nc = cell[1] + d[1];
                    if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && g[nr][nc] == 1) {
                        g[nr][nc] = 2;
                        fresh--;
                        queue.add(new int[]{nr, nc});
                    }
                }
            }
            minutes++;
        }
        return fresh > 0 ? -1 : minutes;
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        check(orangesRotting(new int[][]{{2, 1, 1}, {1, 1, 0}, {0, 1, 1}}) == 4, "45a");
        check(orangesRotting(new int[][]{{2, 1, 1}, {0, 1, 1}, {1, 0, 1}}) == -1, "45b");
        check(orangesRotting(new int[][]{{0, 2}}) == 0, "45c");
        System.out.println("45 java ok");
    }
}
