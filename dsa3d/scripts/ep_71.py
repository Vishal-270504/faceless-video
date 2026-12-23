import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

# ---- 71 Search Insert Position
A = [1, 3, 5, 6]
L = "lo hi mid"
ep(71, 35, "Search Insert Position", "Binary search", "Q71SearchInsert.java",
 [("LeetCode thirty-five, Search Insert Position. Given a sorted array and a target, return the target's index, or the spot where it would be inserted in order.", V([A]), C("LeetCode 35", "Search Insert Position", "Sorted array, one target.", "Find it or its spot.")),
  ("Take one, three, five, six, and the target two. Two is missing, and it would fit between one and three, so the answer is index one.", V([A], {"1": "coral"}), C("Example", "[1, 3, 5, 6], target 2", "->  1")),
  ("Today's topic is binary search. We look at the middle number, and throw away half of the array every time, so it is very fast. Let's write it in Java.", V([A], None, [P("mid", 2, 0, "blue")]), C("Today's topic", "Binary search", "Look at the middle.", "Drop half each step."))],
 [(1, 2, "Class Solution, with a method that takes the sorted array nums and a target, and returns an index.", V([A])),
  (3, None, "lo is the left edge, starting at zero. hi is one past the right edge, so it starts at the array length.", V([A], None, [P("lo", 0, 0, "blue")], (L, [0, 4, "-"]))),
  (4, None, "Keep looping while lo is smaller than hi, because that means some range is still left to search.", V([A], None, [P("lo", 0, 0, "blue")], (L, [0, 4, "-"]))),
  (5, None, "Find the middle index by adding lo and hi, and dividing by two.", V([A], {"2": "blue"}, [P("mid", 2, 0, "blue")], (L, [0, 4, 2]))),
  (6, None, "If the middle number is smaller than the target, everything on its left is too small, so lo becomes mid plus one.", V([A], {"0": "dim", "1": "dim", "2": "dim"}, [P("mid", 2, 0, "blue")], (L, [3, 4, 2]))),
  (7, None, "Otherwise the middle is big enough, so the answer is at mid or further left, and hi becomes mid.", V([A], {"2": "coral", "3": "dim"}, [P("mid", 2, 0, "blue")], (L, [0, 2, 2]))),
  (8, 9, "The brace ends the loop. Now lo equals hi, exactly where the target belongs. Return lo.", V([A], {"1": "green"}, [P("lo", 1, 0, "green")], (L, [1, 1, 1]))),
  (10, 11, "The last two braces close the method and the class. Each step halves the range.", None)],
 [(5, "lo = 0   hi = 4   mid = 2", "Trace target two. lo is zero, hi is four, mid is two, holding five. That is not smaller than two.", V([A], {"2": "blue"}, [P("mid", 2, 0, "blue")], (L, [0, 4, 2]))),
  (7, "lo = 0   hi = 2   mid = 1", "So hi becomes two. Mid is one, holding three, which is also not smaller than two.", V([A], {"1": "blue", "2": "coral", "3": "dim"}, [P("mid", 1, 0, "blue")], (L, [0, 2, 1]))),
  (6, "lo = 0   hi = 1   mid = 0", "So hi becomes one. Mid is zero, holding one. One is smaller than two, so lo moves to one.", V([A], {"0": "dim", "1": "coral", "2": "dim", "3": "dim"}, [P("mid", 0, 0, "blue")], (L, [0, 1, 0]))),
  (9, "lo = 1   hi = 1   answer 1", "Now lo equals hi at one. The loop stops, and we return one. Two belongs at index one.", V([A], {"1": "green"}, [P("lo", 1, 0, "green")], (L, [1, 1, "-"])))],
 ("Time is order log n, because the range halves at every step. Space is order one, since we only keep three numbers.", ["Time  O(log n)", "Space  O(1)"]))
