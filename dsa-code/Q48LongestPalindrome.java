public class Q48LongestPalindrome {
    // walk outward from a centre while both ends match; the palindrome is what is left inside
    static String longestPalindrome(String s) {
        String best = "";
        for (int i = 0; i < s.length(); i++) {
            String odd = expand(s, i, i);  // odd length centred on i
            String even = expand(s, i, i + 1);  // even length between i and i+1
            if (odd.length() > best.length()) best = odd;
            if (even.length() > best.length()) best = even;
        }
        return best;
    }

    static String expand(String s, int l, int r) {
        while (l >= 0 && r < s.length() && s.charAt(l) == s.charAt(r)) {
            l--;
            r++;
        }
        return s.substring(l + 1, r);
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        String a = longestPalindrome("babad");
        check(a.equals("bab") || a.equals("aba"), "48a");
        check(longestPalindrome("cbbd").equals("bb"), "48b");
        check(longestPalindrome("a").equals("a"), "48c");
        System.out.println("48 java ok");
    }
}
