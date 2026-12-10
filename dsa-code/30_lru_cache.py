from collections import OrderedDict


class LRUCache:
    # the dict gives O(1) lookup; the order list gives O(1) move-to-front and evict-oldest
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()  # oldest first, newest last

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)  # a read makes the key the newest
        return self.data[key]

    def put(self, key, value):
        if key in self.data:
            self.data.move_to_end(key)
        self.data[key] = value
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)  # drop the least recently used key


c = LRUCache(2)
c.put(1, 1)
c.put(2, 2)
assert c.get(1) == 1
c.put(3, 3)  # evicts key 2, the least recently used
assert c.get(2) == -1
c.put(4, 4)  # evicts key 1
assert c.get(1) == -1
assert c.get(3) == 3
assert c.get(4) == 4
print("30 python ok")
