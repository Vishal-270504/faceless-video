import java.util.*;

class Solution {
    void merge(int[] a, int m, int[] b, int n) {
        int i = m - 1, j = n - 1, k = m + n - 1;
        while (j >= 0) {
            if (i >= 0 && a[i] > b[j])
                a[k--] = a[i--];
            else
                a[k--] = b[j--];
        }
    }
}

public class Q62MergeSortedArray {
    static int[] run(int[] a, int m, int[] b) { new Solution().merge(a, m, b, b.length); return a; }
    public static void main(String[] args) {
        assert Arrays.equals(run(new int[]{1, 2, 3, 0, 0, 0}, 3, new int[]{2, 5, 6}), new int[]{1, 2, 2, 3, 5, 6});
        assert Arrays.equals(run(new int[]{1}, 1, new int[]{}), new int[]{1});
        assert Arrays.equals(run(new int[]{0}, 0, new int[]{1}), new int[]{1});
        assert Arrays.equals(run(new int[]{4, 5, 6, 0, 0, 0}, 3, new int[]{1, 2, 3}), new int[]{1, 2, 3, 4, 5, 6});
        System.out.println("Q62 ok");
    }
}
