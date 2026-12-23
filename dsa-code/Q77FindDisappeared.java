import java.util.*;

class Solution {
    List<Integer> findDisappearedNumbers(int[] a) {
        List<Integer> res = new ArrayList<>();
        for (int x : a) {
            int i = Math.abs(x) - 1;
            if (a[i] > 0) a[i] = -a[i];
        }
        for (int i = 0; i < a.length; i++)
            if (a[i] > 0) res.add(i + 1);
        return res;
    }
}

public class Q77FindDisappeared {
    static List<Integer> run(int... a) { return new Solution().findDisappearedNumbers(a); }
    public static void main(String[] args) {
        assert run(4, 3, 2, 7, 8, 2, 3, 1).equals(List.of(5, 6));
        assert run(1, 1).equals(List.of(2));
        assert run(1, 2, 3).isEmpty();
        assert run(2, 2).equals(List.of(1));
        System.out.println("Q77 ok");
    }
}
