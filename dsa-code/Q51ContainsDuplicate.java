import java.util.*;

class Solution {
    public boolean containsDuplicate(int[] nums) {
        Set<Integer> seen = new HashSet<>();
        for (int x : nums) {
            if (seen.contains(x)) return true;
            seen.add(x);
        }
        return false;
    }
}

public class Q51ContainsDuplicate {
    public static void main(String[] args) {
        Solution s = new Solution();
        assert s.containsDuplicate(new int[]{1, 2, 3, 1});
        assert !s.containsDuplicate(new int[]{1, 2, 3, 4});
        assert s.containsDuplicate(new int[]{1, 1, 1, 3, 3, 4, 3, 2, 4, 2});
        assert !s.containsDuplicate(new int[]{});
        System.out.println("Q51 ok");
    }
}
