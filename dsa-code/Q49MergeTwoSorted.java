import java.util.ArrayList;
import java.util.List;

public class Q49MergeTwoSorted {
    static class ListNode {
        int val;
        ListNode next;

        ListNode(int val, ListNode next) {
            this.val = val;
            this.next = next;
        }
    }

    static ListNode mergeTwoLists(ListNode a, ListNode b) {
        ListNode dummy = new ListNode(0, null);  // a fake head: no special case for an empty result
        ListNode tail = dummy;
        while (a != null && b != null) {
            if (a.val <= b.val) {  // take the smaller front node
                tail.next = a;
                a = a.next;
            } else {
                tail.next = b;
                b = b.next;
            }
            tail = tail.next;
        }
        tail.next = (a != null) ? a : b;  // one list is empty: attach the rest as is
        return dummy.next;
    }

    static ListNode build(int... values) {
        ListNode head = null;
        for (int i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head);
        return head;
    }

    static List<Integer> toList(ListNode node) {
        List<Integer> out = new ArrayList<>();
        for (ListNode n = node; n != null; n = n.next) out.add(n.val);
        return out;
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        check(toList(mergeTwoLists(build(1, 2, 4), build(1, 3, 4))).equals(List.of(1, 1, 2, 3, 4, 4)), "49a");
        check(toList(mergeTwoLists(null, null)).isEmpty(), "49b");
        check(toList(mergeTwoLists(null, build(0))).equals(List.of(0)), "49c");
        System.out.println("49 java ok");
    }
}
