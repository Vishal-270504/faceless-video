import java.util.*;

public class Q11KthLargest {
    static int findKthLargest(int[] nums, int k) {
        PriorityQueue<Integer> heap = new PriorityQueue<>(); // min-heap of the k largest
        for (int x : nums) {
            heap.offer(x);
            if (heap.size() > k) heap.poll();
        }
        return heap.peek();
    }
    public static void main(String[] a) {
        assert findKthLargest(new int[]{3, 2, 1, 5, 6, 4}, 2) == 5;
        assert findKthLargest(new int[]{3, 2, 3, 1, 2, 4, 5, 5, 6}, 4) == 4;
        assert findKthLargest(new int[]{1}, 1) == 1;
        System.out.println("11 java ok");
    }
}
