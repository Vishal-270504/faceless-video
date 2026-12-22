class Solution {
    public String longestCommonPrefix(String[] s) {
        for (int c = 0; c < s[0].length(); c++) {
            char ch = s[0].charAt(c);
            for (String w : s)
                if (c == w.length()
                    || w.charAt(c) != ch)
                    return s[0].substring(0, c);
        }
        return s[0];
    }
}

public class Q68CommonPrefix {
    static String f(String... a) { return new Solution().longestCommonPrefix(a); }
    public static void main(String[] args) {
        assert f("flower", "flow", "flight").equals("fl");
        assert f("dog", "racecar", "car").equals("");
        assert f("a").equals("a");
        assert f("ab", "a").equals("a");
        assert f("").equals("");
        assert f("same", "same").equals("same");
        System.out.println("Q68 ok");
    }
}
