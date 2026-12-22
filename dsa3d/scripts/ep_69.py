import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from epgen import *

# ---- 69 Max Consecutive Ones
A = [1, 1, 0, 1, 1, 1]
L = "count, best"
ones = {"0": "green", "1": "green"}
ep(69, 485, "Max Consecutive Ones", "Running count", "Q69MaxConsecutiveOnes.java",
 [("LeetCode four eighty-five, Max Consecutive Ones. Given an array of zeros and ones, return the length of the longest run of ones in a row.", V([A]), C("LeetCode 485", "Max Consecutive Ones", "Longest run of 1s", "in a row.")),
  ("Take one, one, zero, one, one, one. The first run has two ones, the last run has three ones, so the answer is three.", V([A], {"3": "green", "4": "green", "5": "green"}), C("Example", "[1, 1, 0, 1, 1, 1]", "->  3")),
  ("Today's topic is the running count. We walk once, count the current run, and remember the best run so far. A zero resets the count. Let's write it in Java.", V([A], None, None, (L, [0, 0])), C("Today's topic", "Running count", "count = current run.", "best = longest run."))],
 [(1, 2, "Class Solution, with a method that takes the array nums and returns the longest run of ones.", None),
  (3, None, "Two counters. Count is the current run of ones, best is the longest run seen so far, and both start at zero.", V([A], None, None, (L, [0, 0]))),
  (4, None, "Loop over each number x in nums, one at a time, from left to right.", V([A], {"0": "blue"}, [P("x", 0, 0, "blue")], (L, [0, 0]))),
  (5, None, "If x is one, the run goes on, so we add one to count.", V([A], {"1": "blue"}, [P("x", 1, 0, "blue")], (L, [2, 1]))),
  (6, None, "Else x is zero, which breaks the run, so we reset count back to zero.", V([A], {"2": "coral"}, [P("x", 2, 0, "blue")], (L, [0, 2]), )),
  (7, 8, "After each number, keep the bigger of best and count, so best always remembers the longest run. Then the brace ends the loop.", V([A], {"a1": "green"}, [P("x", 2, 0, "blue")], (L, [0, 2]))),
  (9, 11, "Return best. The last two braces close the method and the class.", V([A], {"3": "green", "4": "green", "5": "green", "a1": "green"}, None, (L, [3, 3])))],
 [(7, "x = 1   count = 2   best = 2", "Trace one, one, zero, one, one, one. The first two ones push count to two, and best to two.", V([A], {"0": "green", "1": "green"}, [P("x", 1, 0, "blue")], (L, [2, 2]))),
  (6, "x = 0   count = 0   best = 2", "The zero at index two resets count to zero. But best stays at two.", V([A], {"2": "coral", "0": "dim", "1": "dim"}, [P("x", 2, 0, "blue")], (L, [0, 2]))),
  (7, "x = 1   count = 2   best = 2", "The ones at index three and four build count back up to two. Best stays two.", V([A], {"3": "green", "4": "green", "0": "dim", "1": "dim"}, [P("x", 4, 0, "blue")], (L, [2, 2]))),
  (7, "x = 1   count = 3   best = 3", "The last one makes count three, which beats best, so best becomes three. That is the answer.", V([A], {"3": "green", "4": "green", "5": "green", "a1": "coral"}, [P("x", 5, 0, "blue")], (L, [3, 3])))],
 ("Time is order n, one pass over the array. Space is order one, because we only keep two counters and never build a new array.", ["Time  O(n)", "Space  O(1)"]))
