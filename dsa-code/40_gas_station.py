def can_complete_circuit(gas, cost):
    total = 0  # whole loop: if this is negative, no start works
    tank = 0  # fuel since the current start
    start = 0
    for i in range(len(gas)):
        diff = gas[i] - cost[i]
        total += diff
        tank += diff
        if tank < 0:  # cannot reach station i+1 from this start, so every start up to i fails too
            start = i + 1
            tank = 0
    return start if total >= 0 else -1


assert can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
assert can_complete_circuit([2, 3, 4], [3, 4, 3]) == -1
print("40 python ok")
