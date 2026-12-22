import java.util.*;

class Solution {
    public boolean searchMatrix(int[][] m, int t) {
        int r = 0, c = m[0].length - 1;
        while (r < m.length && c >= 0) {
            if (m[r][c] == t) return true;
            if (m[r][c] > t) c--;
            else r++;
        }
        return false;
    }
}

public class Q59SearchMatrixII {
    public static void main(String[] args) {
        Solution s = new Solution();
        int[][] m = {{1, 4, 7, 11}, {2, 5, 8, 12}, {3, 6, 9, 16}, {10, 13, 14, 17}};
        assert s.searchMatrix(m, 5);
        assert s.searchMatrix(m, 17);
        assert !s.searchMatrix(m, 15);
        assert !s.searchMatrix(m, 0);
        System.out.println("Q59 ok");
    }
}
