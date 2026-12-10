from collections import deque


def max_sliding_window(nums, k):
    dq = deque()  # indices; their values decrease from front to back
    out = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()  # smaller values can never be a window maximum again
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()  # the front index has slid out of the window
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out


assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
assert max_sliding_window([1], 1) == [1]
assert max_sliding_window([9, 8, 7], 1) == [9, 8, 7]
print("21 python ok")
