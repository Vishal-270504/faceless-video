class NumArray:
    def __init__(self, nums):
        self.prefix = [0]
        for x in nums:
            self.prefix.append(self.prefix[-1] + x)

    def sum_range(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]

a = NumArray([-2, 0, 3, -5, 2, -1])
assert a.sum_range(0, 2) == 1
assert a.sum_range(2, 5) == -1
assert a.sum_range(0, 5) == -3
print("03 python ok")
