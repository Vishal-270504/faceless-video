import java.util.ArrayList;
import java.util.List;

public class Q47Permutations {
    static List<List<Integer>> permute(int[] nums) {
        List<List<Integer>> out = new ArrayList<>();
        dfs(nums, new boolean[nums.length], new ArrayList<>(), out);
        return out;
    }

    static void dfs(int[] nums, boolean[] used, List<Integer> path, List<List<Integer>> out) {
        if (path.size() == nums.length) {
            out.add(new ArrayList<>(path));  // copy the path, it changes after this
            return;
        }
        for (int i = 0; i < nums.length; i++) {
            if (used[i]) continue;
            used[i] = true;  // choose
            path.add(nums[i]);
            dfs(nums, used, path, out);  // explore
            path.remove(path.size() - 1);  // undo
            used[i] = false;
        }
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        List<List<Integer>> three = permute(new int[]{1, 2, 3});
        check(three.size() == 6, "47a");
        check(three.contains(List.of(1, 2, 3)) && three.contains(List.of(3, 2, 1)), "47b");
        check(permute(new int[]{1, 2, 3, 4}).size() == 24, "47c");  // 4 x 3 x 2 x 1
        System.out.println("47 java ok");
    }
}
