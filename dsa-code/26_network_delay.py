import heapq


def network_delay(times, n, k):
    graph = [[] for _ in range(n + 1)]
    for u, v, w in times:
        graph[u].append((v, w))
    dist = [float("inf")] * (n + 1)
    dist[k] = 0
    heap = [(0, k)]  # always expand the closest unfinished node next
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # stale entry: a shorter path was already found
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
    best = max(dist[1:])  # the signal reaches everyone when the slowest node is reached
    return -1 if best == float("inf") else best


assert network_delay([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) == 2
assert network_delay([[1, 2, 1]], 2, 2) == -1
assert network_delay([[1, 2, 1]], 2, 1) == 1
print("26 python ok")
