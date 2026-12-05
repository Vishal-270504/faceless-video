def num_islands(grid):
    if not grid:
        return 0
    grid = [row[:] for row in grid]  # work on a copy so the caller's grid is unchanged

    def sink(r, c):
        # turn the whole connected land piece into water, one cell at a time
        if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]) or grid[r][c] != "1":
            return
        grid[r][c] = "0"
        sink(r + 1, c)
        sink(r - 1, c)
        sink(r, c + 1)
        sink(r, c - 1)

    count = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == "1":
                count += 1
                sink(r, c)
    return count

g1 = [list("11110"), list("11010"), list("11000"), list("00000")]
g2 = [list("11000"), list("11000"), list("00100"), list("00011")]
assert num_islands(g1) == 1
assert num_islands(g2) == 3
assert num_islands([]) == 0
assert g1[0][0] == "1"  # input not changed
print("14 python ok")
