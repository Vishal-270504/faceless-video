def subarray_sum(nums, k):
    # prefix sum: total so far. A subarray sums to k if an earlier prefix equals total - k
    seen = {0: 1}  # prefix value -> how many times it appeared
    total = 0
    count = 0
    for x in nums:
        total += x
        count += seen.get(total - k, 0)
        seen[total] = seen.get(total, 0) + 1
    return count


assert subarray_sum([1, 1, 1], 2) == 2
assert subarray_sum([1, 2, 3], 3) == 2  # [1, 2] and [3]
assert subarray_sum([1, -1, 0], 0) == 3
print("35 python ok")
