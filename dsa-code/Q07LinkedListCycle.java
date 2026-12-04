public class Q07LinkedListCycle {
    static class ListNode {
        int val; ListNode next;
        ListNode(int v) { val = v; }
    }
    static boolean hasCycle(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) return true;
        }
        return false;
    }
    public static void main(String[] a) {
        ListNode[] n = {new ListNode(3), new ListNode(2), new ListNode(0), new ListNode(-4)};
        for (int i = 0; i < 3; i++) n[i].next = n[i + 1];
        assert !hasCycle(n[0]);
        n[3].next = n[1];
        assert hasCycle(n[0]);
        assert !hasCycle(null);
        System.out.println("07 java ok");
    }
}
