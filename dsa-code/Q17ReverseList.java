import java.util.*;

public class Q17ReverseList {
    static class ListNode {
        int val;
        ListNode next;
        ListNode(int v, ListNode n) { val = v; next = n; }
    }

    static ListNode reverseList(ListNode head) {
        ListNode prev = null;
        while (head != null) {
            ListNode nxt = head.next; // save the rest of the list before we cut it
            head.next = prev;         // point this node backwards
            prev = head;              // move prev forward
            head = nxt;               // move head forward
        }
        return prev;
    }

    static ListNode build(int[] values) {
        ListNode head = null;
        for (int i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head);
        return head;
    }

    static List<Integer> toList(ListNode head) {
        List<Integer> out = new ArrayList<>();
        for (; head != null; head = head.next) out.add(head.val);
        return out;
    }

    public static void main(String[] a) {
        assert toList(reverseList(build(new int[]{1, 2, 3, 4, 5}))).equals(List.of(5, 4, 3, 2, 1));
        assert toList(reverseList(build(new int[]{1, 2}))).equals(List.of(2, 1));
        assert reverseList(null) == null;
        System.out.println("17 java ok");
    }
}
