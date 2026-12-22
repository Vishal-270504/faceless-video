class Solution {
    public int firstUniqChar(String s) {
        int[] cnt = new int[26];
        for (char c : s.toCharArray()) {
            cnt[c - 'a']++;
        }
        for (int i = 0; i < s.length(); i++) {
            if (cnt[s.charAt(i) - 'a'] == 1)
                return i;
        }
        return -1;
    }
}

public class Q65FirstUnique {
    public static void main(String[] args) {
        Solution x = new Solution();
        assert x.firstUniqChar("aabdb") == 3;
        assert x.firstUniqChar("leetcode") == 0;
        assert x.firstUniqChar("loveleetcode") == 2;
        assert x.firstUniqChar("aabb") == -1;
        assert x.firstUniqChar("z") == 0;
        System.out.println("Q65 ok");
    }
}
