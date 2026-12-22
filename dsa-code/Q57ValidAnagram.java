import java.util.*;

class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) return false;
        int[] cnt = new int[26];
        for (int i = 0; i < s.length(); i++) {
            cnt[s.charAt(i) - 'a']++;
            cnt[t.charAt(i) - 'a']--;
        }
        for (int c : cnt) if (c != 0) return false;
        return true;
    }
}

public class Q57ValidAnagram {
    public static void main(String[] args) {
        Solution s = new Solution();
        assert s.isAnagram("listen", "silent");
        assert !s.isAnagram("rat", "car");
        assert !s.isAnagram("a", "ab");
        assert s.isAnagram("anagram", "nagaram");
        System.out.println("Q57 ok");
    }
}
