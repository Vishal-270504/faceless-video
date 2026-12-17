from collections import deque


def oranges_rotting(grid):
    # multi-source BFS: every rotten orange starts the queue, so the whole grid spreads in rounds
    g = [row[:] for row in grid]
    queue = deque()
    fresh = 0
    for r in range(len(g)):
        for c in range(len(g[0])):
            if g[r][c] == 2:
                queue.append((r, c))
            elif g[r][c] == 1:
                fresh += 1
    minutes = 0
    while queue and fresh:
        for _ in range(len(queue)):  # one round = one minute
            r, c = queue.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < len(g) and 0 <= nc < len(g[0]) and g[nr][nc] == 1:
                    g[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc))
        minutes += 1
    return -1 if fresh else minutes


assert oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4
assert oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1  # one orange is cut off
assert oranges_rotting([[0, 2]]) == 0
print("45 python ok")
