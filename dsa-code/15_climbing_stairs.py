def climb_stairs(n):
    # ways(n) = ways(n-1) + ways(n-2); keep only the last two values
    a, b = 1, 1  # ways for 0 and 1 stairs (b is the answer for the current step)
    for _ in range(n - 1):
        a, b = b, a + b
    return b

assert climb_stairs(1) == 1
assert climb_stairs(2) == 2
assert climb_stairs(3) == 3
assert climb_stairs(5) == 8
assert climb_stairs(10) == 89
print("15 python ok")
