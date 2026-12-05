def can_jump(nums):
    reach = 0  # the farthest index we know we can stand on
    for i, jump in enumerate(nums):
        if i > reach:
            return False  # we are stuck before this index
        reach = max(reach, i + jump)
    return True

assert can_jump([2, 3, 1, 1, 4]) is True
assert can_jump([3, 2, 1, 0, 4]) is False
assert can_jump([0]) is True
assert can_jump([2, 0, 0]) is True
print("18 python ok")
