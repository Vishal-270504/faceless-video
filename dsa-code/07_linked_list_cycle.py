class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False

nodes = [ListNode(i) for i in (3, 2, 0, -4)]
for a, b in zip(nodes, nodes[1:]):
    a.next = b
assert not has_cycle(nodes[0])
nodes[-1].next = nodes[1]
assert has_cycle(nodes[0])
assert not has_cycle(None)
print("07 python ok")
