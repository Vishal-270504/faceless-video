def longest_consecutive(nums):
    seen = set(nums)  # one hash lookup per check
    best = 0
    for x in seen:
        if x - 1 in seen:
            continue  # not a start of a run: skip it
        length = 1
        while x + length in seen:
            length += 1
        best = max(best, length)
    return best


assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4  # 1, 2, 3, 4
assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
assert longest_consecutive([]) == 0
print("33 python ok")
