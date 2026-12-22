class Solution {
    public boolean isPalindrome(String s) {
        s = s.toLowerCase().replaceAll("\\W|_", "");
        int l = 0, r = s.length() - 1;
        while (l < r) {
            if (s.charAt(l++) != s.charAt(r--))
                return false;
        }
        return true;
    }
}

public class Q64ValidPalindrome {
    static boolean run(String s) { return new Solution().isPalindrome(s); }
    public static void main(String[] args) {
        assert run("A man, a plan, a canal: Panama");
        assert !run("race a car");
        assert run(" ");
        assert run("");
        assert !run("0P");
        assert run("Ab,Ba");
        System.out.println("Q64 ok");
    }
}
