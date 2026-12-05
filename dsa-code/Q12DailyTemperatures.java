import java.util.*;

public class Q12DailyTemperatures {
    static int[] dailyTemperatures(int[] t) {
        int[] ans = new int[t.length];
        Deque<Integer> stack = new ArrayDeque<>(); // days still waiting for a warmer day
        for (int i = 0; i < t.length; i++) {
            while (!stack.isEmpty() && t[stack.peek()] < t[i]) {
                int j = stack.pop();
                ans[j] = i - j;
            }
            stack.push(i);
        }
        return ans;
    }
    public static void main(String[] a) {
        assert Arrays.equals(dailyTemperatures(new int[]{73, 74, 75, 71, 69, 72, 76, 73}), new int[]{1, 1, 4, 2, 1, 1, 0, 0});
        assert Arrays.equals(dailyTemperatures(new int[]{30, 40, 50, 60}), new int[]{1, 1, 1, 0});
        assert Arrays.equals(dailyTemperatures(new int[]{30, 20, 10}), new int[]{0, 0, 0});
        System.out.println("12 java ok");
    }
}
