def rob(nums):
    # take = best total if this house is robbed, skip = best total if it is not
    take = 0
    skip = 0
    for x in nums:
        take, skip = skip + x, max(skip, take)
    return max(take, skip)


assert rob([1, 2, 3, 1]) == 4  # 1 + 3
assert rob([2, 7, 9, 3, 1]) == 12  # 2 + 9 + 1
assert rob([2, 1]) == 2
print("42 python ok")
