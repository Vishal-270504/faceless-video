def unique_paths(m, n):
    # one row of counts: row[j] = ways to reach column j in the current row
    row = [1] * n  # the top row: one way each
    for _ in range(1, m):
        for j in range(1, n):
            row[j] += row[j - 1]  # from above (old row[j]) plus from the left (row[j-1])
    return row[-1]


assert unique_paths(3, 7) == 28
assert unique_paths(3, 2) == 3
assert unique_paths(1, 1) == 1
print("41 python ok")
