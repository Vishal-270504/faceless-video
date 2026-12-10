from collections import deque


def can_finish(num_courses, prereqs):
    graph = [[] for _ in range(num_courses)]
    indeg = [0] * num_courses  # how many prerequisites are still unfinished
    for course, pre in prereqs:
        graph[pre].append(course)
        indeg[course] += 1
    ready = deque(c for c in range(num_courses) if indeg[c] == 0)
    done = 0
    while ready:
        c = ready.popleft()
        done += 1
        for nxt in graph[c]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:  # all its prerequisites are finished now
                ready.append(nxt)
    return done == num_courses  # a cycle leaves some courses stuck with indegree > 0


assert can_finish(2, [[1, 0]]) is True
assert can_finish(2, [[1, 0], [0, 1]]) is False
assert can_finish(4, [[1, 0], [2, 1], [3, 2]]) is True
assert can_finish(3, []) is True
print("25 python ok")
