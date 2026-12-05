def min_eating_speed(piles, h):
    lo, hi = 1, max(piles)  # the answer is a speed between 1 and the biggest pile
    while lo < hi:
        mid = (lo + hi) // 2
        hours = sum((p + mid - 1) // mid for p in piles)  # round up per pile
        if hours <= h:
            hi = mid      # this speed works, try slower
        else:
            lo = mid + 1  # too slow, go faster
    return lo

assert min_eating_speed([3, 6, 7, 11], 8) == 4
assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23
print("20 python ok")
