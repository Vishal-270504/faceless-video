import java.util.*;

class Solution {
    int[][] matrixReshape(int[][] m, int r, int c) {
        int h = m.length, w = m[0].length;
        if (h * w != r * c) return m;
        int[][] res = new int[r][c];
        for (int i = 0; i < h * w; i++)
            res[i / c][i % c] = m[i / w][i % w];
        return res;
    }
}

public class Q78Reshape {
    static int[][] run(int[][] m, int r, int c) { return new Solution().matrixReshape(m, r, c); }
    public static void main(String[] args) {
        int[][] m = {{1, 2}, {3, 4}};
        assert Arrays.deepEquals(run(m, 1, 4), new int[][]{{1, 2, 3, 4}});
        assert Arrays.deepEquals(run(m, 2, 4), m);
        assert Arrays.deepEquals(run(m, 4, 1), new int[][]{{1}, {2}, {3}, {4}});
        assert Arrays.deepEquals(run(new int[][]{{1, 2, 3, 4}}, 2, 2), m);
        System.out.println("Q78 ok");
    }
}
