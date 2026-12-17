def erase_overlap_intervals(intervals):
    # keep the interval that ends earliest; drop any interval that starts before the kept end
    intervals.sort(key=lambda x: x[1])
    end = float("-inf")
    removed = 0
    for start, stop in intervals:
        if start >= end:
            end = stop
        else:
            removed += 1
    return removed


assert erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
assert erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]) == 2
assert erase_overlap_intervals([[1, 2], [2, 3]]) == 0  # touching is not overlapping
print("39 python ok")
