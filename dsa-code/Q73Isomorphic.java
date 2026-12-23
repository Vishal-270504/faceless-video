import java.util.*;

class Solution {
    boolean isIsomorphic(String s, String t) {
        int[] a = new int[256], b = new int[256];
        for (int i = 0; i < s.length(); i++) {
            char x = s.charAt(i), y = t.charAt(i);
            if (a[x] != b[y]) return false;
            a[x] = i + 1;
            b[y] = i + 1;
        }
        return true;
    }
}

public class Q73Isomorphic {
    static boolean run(String s, String t) { return new Solution().isIsomorphic(s, t); }
    public static void main(String[] args) {
        assert run("egg", "add");
        assert !run("foo", "bar");
        assert run("paper", "title");
        assert !run("badc", "baba");
        assert run("a", "a");
        System.out.println("Q73 ok");
    }
}
