import java.util.*;

public class Q10MergeIntervals {
    static int[][] merge(int[][] intervals) {
        Arrays.sort(intervals, (x, y) -> Integer.compare(x[0], y[0]));
        List<int[]> merged = new ArrayList<>();
        for (int[] cur : intervals) {
            if (merged.isEmpty() || merged.get(merged.size() - 1)[1] < cur[0]) {
                merged.add(new int[]{cur[0], cur[1]});
            } else {
                int[] last = merged.get(merged.size() - 1);
                last[1] = Math.max(last[1], cur[1]);
            }
        }
        return merged.toArray(new int[merged.size()][]);
    }
    public static void main(String[] a) {
        assert Arrays.deepToString(merge(new int[][]{{1, 3}, {2, 6}, {8, 10}, {15, 18}})).equals("[[1, 6], [8, 10], [15, 18]]");
        assert Arrays.deepToString(merge(new int[][]{{1, 4}, {4, 5}})).equals("[[1, 5]]");
        assert Arrays.deepToString(merge(new int[][]{{1, 4}, {0, 0}})).equals("[[0, 0], [1, 4]]");
        System.out.println("10 java ok");
    }
}
