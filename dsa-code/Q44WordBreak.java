import java.util.Arrays;
import java.util.List;

public class Q44WordBreak {
    // ok[i] is true when the first i characters can be split into dictionary words
    static boolean wordBreak(String s, List<String> words) {
        boolean[] ok = new boolean[s.length() + 1];
        ok[0] = true;
        for (int i = 1; i <= s.length(); i++) {
            for (String w : words) {
                int start = i - w.length();
                if (start >= 0 && ok[start] && s.startsWith(w, start)) {
                    ok[i] = true;
                    break;
                }
            }
        }
        return ok[s.length()];
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        check(wordBreak("leetcode", Arrays.asList("leet", "code")), "44a");
        check(wordBreak("applepenapple", Arrays.asList("apple", "pen")), "44b");
        check(!wordBreak("catsandog", Arrays.asList("cats", "dog", "sand", "and", "cat")), "44c");
        System.out.println("44 java ok");
    }
}
