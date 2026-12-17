import java.util.HashSet;
import java.util.Set;

public class Q33LongestConsecutive {
    static int longestConsecutive(int[] nums) {
        Set<Integer> seen = new HashSet<>();  // one hash lookup per check
        for (int x : nums) seen.add(x);
        int best = 0;
        for (int x : seen) {
            if (seen.contains(x - 1)) continue;  // not a start of a run: skip it
            int length = 1;
            while (seen.contains(x + length)) length++;
            best = Math.max(best, length);
        }
        return best;
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        check(longestConsecutive(new int[]{100, 4, 200, 1, 3, 2}) == 4, "33a");
        check(longestConsecutive(new int[]{0, 3, 7, 2, 5, 8, 4, 6, 0, 1}) == 9, "33b");
        check(longestConsecutive(new int[]{}) == 0, "33c");
        System.out.println("33 java ok");
    }
}
