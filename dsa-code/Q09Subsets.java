import java.util.*;

public class Q09Subsets {
    static List<List<Integer>> subsets(int[] nums) {
        List<List<Integer>> result = new ArrayList<>();
        backtrack(nums, 0, new ArrayList<>(), result);
        return result;
    }
    static void backtrack(int[] nums, int start, List<Integer> path, List<List<Integer>> result) {
        result.add(new ArrayList<>(path));
        for (int i = start; i < nums.length; i++) {
            path.add(nums[i]);
            backtrack(nums, i + 1, path, result);
            path.remove(path.size() - 1);
        }
    }
    public static void main(String[] a) {
        List<List<Integer>> got = subsets(new int[]{1, 2, 3});
        assert got.size() == 8;
        assert got.contains(List.of()) && got.contains(List.of(1, 2, 3)) && got.contains(List.of(2));
        System.out.println("09 java ok");
    }
}
