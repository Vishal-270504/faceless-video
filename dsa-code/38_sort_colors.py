def sort_colors(nums):
    # three zones: 0s left of lo, 1s between lo and i, unknown from i to hi, 2s right of hi
    lo, i, hi = 0, 0, len(nums) - 1
    while i <= hi:
        if nums[i] == 0:
            nums[lo], nums[i] = nums[i], nums[lo]
            lo += 1
            i += 1
        elif nums[i] == 2:
            nums[i], nums[hi] = nums[hi], nums[i]  # do not move i: the swapped value is still unknown
            hi -= 1
        else:
            i += 1
    return nums


assert sort_colors([2, 0, 2, 1, 1, 0]) == [0, 0, 1, 1, 2, 2]
assert sort_colors([2, 0, 1]) == [0, 1, 2]
print("38 python ok")
