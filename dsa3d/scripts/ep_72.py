import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

# ---- 72 Sqrt(x)
A = [0, 1, 2, 3, 4, 5, 6, 7, 8]
L = "lo hi mid"
ep(72, 69, "Sqrt x", "Binary search on the answer", "Q72Sqrt.java",
 [("LeetCode sixty-nine, Square Root of x. Given a non-negative integer x, return its square root rounded down. No built-in root function allowed.", V([A]), C("LeetCode 69", "Sqrt(x)", "Square root, rounded down.", "No built-in root.")),
  ("Take x equal to eight. The square root of eight is about two point eight, and rounded down that is two, so the answer for x equal to eight is two.", V([A], {"2": "coral"}), C("Example", "x = 8", "->  2")),
  ("Today's topic is binary search on the answer. We search the range from zero to x for the biggest number whose square still fits. Let's write it in Java.", V([A], None, [P("lo", 0, 0, "blue"), P("hi", 8, 0, "blue")]), C("Today's topic", "Binary search on the answer", "Search the answer range.", "Biggest m with m*m <= x."))],
 [(1, 2, "Class Solution, with a method that takes x and returns the root as an int.", V([A])),
  (3, None, "The answer lies between lo and hi, so lo starts at zero and hi at x. They are long numbers, so squaring them never overflows.", V([A], None, [P("lo", 0, 0, "blue"), P("hi", 8, 0, "blue")], (L, [0, 8, "-"]))),
  (4, None, "Loop while lo is smaller than hi, so more than one candidate is left.", V([A], None, [P("lo", 0, 0, "blue"), P("hi", 8, 0, "blue")], (L, [0, 8, "-"]))),
  (5, None, "Take the middle, rounded up by adding one first. Otherwise lo could get stuck when two candidates are left.", V([A], {"4": "blue"}, [P("lo", 0, 0, "blue"), P("hi", 8, 0, "blue"), P("mid", 4, 0, "blue")], (L, [0, 8, 4]))),
  (6, None, "If mid times mid is at most x, then mid could be the answer, so we keep it and lo moves up to mid.", V([A], {"2": "green", "0": "dim", "1": "dim"}, [P("mid", 2, 0, "blue")], (L, [2, 3, 2]))),
  (7, None, "Otherwise mid is too big, and so is everything above it. The new hi is mid minus one.", V([A], {"4": "coral", "5": "dim", "6": "dim", "7": "dim", "8": "dim"}, [P("mid", 4, 0, "blue")], (L, [0, 3, 4]))),
  (8, 9, "The brace ends the loop. When lo and hi meet, that number is the biggest one whose square fits. Return it as an int.", V([A], {"2": "green"}, [P("lo", 2, 0, "green")], (L, [2, 2, "-"]))),
  (10, 11, "The last two braces close the method and the class.", None)],
 [(5, "lo = 0   hi = 8   mid = 4", "Trace x equal to eight. lo is zero, hi is eight, mid is four. Four squared is sixteen, too big.", V([A], {"4": "coral"}, [P("mid", 4, 0, "blue")], (L, [0, 8, 4]))),
  (7, "lo = 0   hi = 3   mid = 2", "So hi becomes three. Mid is two, and two squared is four, which fits. lo moves to two.", V([A], {"2": "green", "4": "dim", "5": "dim", "6": "dim", "7": "dim", "8": "dim"}, [P("mid", 2, 0, "blue")], (L, [0, 3, 2]))),
  (7, "lo = 2   hi = 3   mid = 3", "Now mid is three. Nine is bigger than eight, so hi becomes two.", V([A], {"2": "green", "3": "coral", "4": "dim", "5": "dim", "6": "dim", "7": "dim", "8": "dim"}, [P("mid", 3, 0, "blue")], (L, [2, 3, 3]))),
  (9, "lo = 2   hi = 2   answer 2", "lo and hi are both two. The loop stops and we return two. That matches the example.", V([A], {"2": "green"}, [P("lo", 2, 0, "green")], (L, [2, 2, "-"])))],
 ("Time is order log x, because the search range halves each step. Space is order one, since we keep only a few numbers.", ["Time  O(log x)", "Space  O(1)"]))
