def single_number(nums):
    ans = 0
    for x in nums:
        ans ^= x  # equal numbers cancel to 0, so only the single one is left
    return ans

assert single_number([2, 2, 1]) == 1
assert single_number([4, 1, 2, 1, 2]) == 4
assert single_number([7]) == 7
print("19 python ok")
