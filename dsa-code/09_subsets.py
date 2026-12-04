def subsets(nums):
    result = []
    def backtrack(start, path):
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    backtrack(0, [])
    return result

got = sorted(subsets([1, 2, 3]))
assert len(got) == 8
assert [] in got and [1, 2, 3] in got and [2] in got
print("09 python ok")
