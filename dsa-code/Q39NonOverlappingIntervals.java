import java.util.Arrays;

public class Q39NonOverlappingIntervals {
    // keep the interval that ends earliest; drop any interval that starts before the kept end
    static int eraseOverlapIntervals(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[1], b[1]));
        int end = Integer.MIN_VALUE;
        int removed = 0;
        for (int[] iv : intervals) {
            if (iv[0] >= end) {
                end = iv[1];
            } else {
                removed++;
            }
        }
        return removed;
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        check(eraseOverlapIntervals(new int[][]{{1, 2}, {2, 3}, {3, 4}, {1, 3}}) == 1, "39a");
        check(eraseOverlapIntervals(new int[][]{{1, 2}, {1, 2}, {1, 2}}) == 2, "39b");
        check(eraseOverlapIntervals(new int[][]{{1, 2}, {2, 3}}) == 0, "39c");
        System.out.println("39 java ok");
    }
}
