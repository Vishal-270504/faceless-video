class Solution {
    boolean isSubsequence(String s, String t) {
        int i = 0, n = s.length();
        for (char c : t.toCharArray()) {
            if (i < n && c == s.charAt(i)) i++;
        }
        return i == n;
    }
}

public class Q67IsSubsequence {
    public static void main(String[] args) {
        Solution x = new Solution();
        assert x.isSubsequence("abc", "ahbgdc");
        assert !x.isSubsequence("axc", "ahbgdc");
        assert x.isSubsequence("", "abc");
        assert x.isSubsequence("", "");
        assert !x.isSubsequence("a", "");
        assert !x.isSubsequence("aa", "a");
        System.out.println("Q67 ok");
    }
}
