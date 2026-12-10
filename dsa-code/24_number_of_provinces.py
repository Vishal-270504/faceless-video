def find_circles(is_connected):
    n = len(is_connected)
    parent = list(range(n))  # each city starts as its own group

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving keeps trees short
            x = parent[x]
        return x

    groups = n
    for i in range(n):
        for j in range(i + 1, n):
            if is_connected[i][j]:
                ri, rj = find(i), find(j)
                if ri != rj:  # two groups merge into one
                    parent[ri] = rj
                    groups -= 1
    return groups


assert find_circles([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) == 2
assert find_circles([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) == 3
assert find_circles([[1, 1, 1], [1, 1, 1], [1, 1, 1]]) == 1
print("24 python ok")
