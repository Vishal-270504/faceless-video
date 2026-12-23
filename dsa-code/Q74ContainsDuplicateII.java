import java.util.*;

class Solution {
    boolean containsNearbyDuplicate(int[] a, int k){
        var last = new HashMap<Integer, Integer>();
        for (int i = 0; i < a.length; i++) {
            Integer j = last.get(a[i]);
            if (j != null && i - j <= k)
                return true;
            last.put(a[i], i);
        }
        return false;
    }
}

public class Q74ContainsDuplicateII {
    static boolean run(int[] a, int k) { return new Solution().containsNearbyDuplicate(a, k); }
    public static void main(String[] args) {
        assert run(new int[]{1, 2, 3, 1}, 3);
        assert run(new int[]{1, 0, 1, 1}, 1);
        assert !run(new int[]{1, 2, 3, 1, 2, 3}, 2);
        assert !run(new int[]{1}, 1);
        System.out.println("Q74 ok");
    }
}
