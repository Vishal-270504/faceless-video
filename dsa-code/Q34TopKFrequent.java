import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Q34TopKFrequent {
    // bucket[c] holds every number that appears exactly c times
    static List<Integer> topKFrequent(int[] nums, int k) {
        Map<Integer, Integer> count = new HashMap<>();
        for (int x : nums) count.merge(x, 1, Integer::sum);
        List<List<Integer>> buckets = new ArrayList<>();
        for (int i = 0; i <= nums.length; i++) buckets.add(new ArrayList<>());
        for (Map.Entry<Integer, Integer> e : count.entrySet()) {
            buckets.get(e.getValue()).add(e.getKey());
        }
        List<Integer> out = new ArrayList<>();
        for (int c = buckets.size() - 1; c > 0; c--) {  // most frequent first
            for (int x : buckets.get(c)) {
                out.add(x);
                if (out.size() == k) return out;
            }
        }
        return out;
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        List<Integer> top = topKFrequent(new int[]{1, 1, 1, 2, 2, 3}, 2);
        check(top.size() == 2 && top.contains(1) && top.contains(2), "34a");
        check(topKFrequent(new int[]{1}, 1).equals(List.of(1)), "34b");
        System.out.println("34 java ok");
    }
}
