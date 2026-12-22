import java.util.*;

class Solution {
    public int majorityElement(int[] nums) {
        int cand = 0, count = 0;
        for (int x : nums) {
            if (count == 0) cand = x;
            count += (x == cand) ? 1 : -1;
        }
        return cand;
    }
}

public class Q54MajorityElement {
    public static void main(String[] args) {
        Solution s = new Solution();
        assert s.majorityElement(new int[]{3, 2, 3}) == 3;
        assert s.majorityElement(new int[]{2, 2, 1, 1, 1, 2, 2}) == 2;
        assert s.majorityElement(new int[]{5}) == 5;
        System.out.println("Q54 ok");
    }
}
