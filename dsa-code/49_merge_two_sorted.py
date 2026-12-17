class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


def merge_two_lists(a, b):
    dummy = ListNode(0)  # a fake head: no special case for an empty result
    tail = dummy
    while a and b:
        if a.val <= b.val:  # take the smaller front node
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next
    tail.next = a or b  # one list is empty: attach the rest as is
    return dummy.next


def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


assert to_list(merge_two_lists(build([1, 2, 4]), build([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
assert to_list(merge_two_lists(None, None)) == []
assert to_list(merge_two_lists(None, build([0]))) == [0]
print("49 python ok")
