import java.util.*;

class Solution {
    String reverseVowels(String s) {
        String v = "aeiouAEIOU";
        Deque<Character> st = new ArrayDeque<>();
        char[] c = s.toCharArray();
        for (char x : c)
            if (v.indexOf(x) >= 0) st.push(x);
        for (int i = 0; i < c.length; i++)
            if (v.indexOf(c[i]) >= 0)
                c[i] = st.pop();
        return new String(c);
    }
}

public class Q75ReverseVowels {
    static String run(String s) { return new Solution().reverseVowels(s); }
    public static void main(String[] args) {
        assert run("hello").equals("holle");
        assert run("leetcode").equals("leotcede");
        assert run("xyz").equals("xyz");
        assert run("aA").equals("Aa");
        assert run("").equals("");
        System.out.println("Q75 ok");
    }
}
