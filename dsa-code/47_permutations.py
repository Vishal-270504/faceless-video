def permute(nums):
    out = []
    path = []
    used = [False] * len(nums)

    def dfs():
        if len(path) == len(nums):
            out.append(path[:])  # copy the path, it changes after this
            return
        for i, x in enumerate(nums):
            if used[i]:
                continue
            used[i] = True  # choose
            path.append(x)
            dfs()  # explore
            path.pop()  # undo
            used[i] = False

    dfs()
    return out


assert sorted(permute([1, 2, 3])) == [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
assert len(permute([1, 2, 3, 4])) == 24  # 4 x 3 x 2 x 1
print("47 python ok")
