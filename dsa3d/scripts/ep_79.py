import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

# ---- 79 Can Place Flowers
A = [1, 0, 0, 0, 1]
L = "n left"
ep(79, 605, "Can Place Flowers", "Greedy scan", "Q79PlaceFlowers.java",
 [("LeetCode six oh five, Can Place Flowers. In a flowerbed, zero is empty and one is planted. No two flowers may be adjacent. Can we plant n more?", V([A]), C("LeetCode 605", "Can Place Flowers", "0 = empty, 1 = flower.", "No two flowers adjacent.")),
  ("Take one, zero, zero, zero, one, with n equal to one. The middle plot has empty neighbors, so one flower fits. True. With n equal to two, false.", V([A], {"2": "coral"}), C("Example", "[1,0,0,0,1], n = 1", "->  true")),
  ("Today's topic is a greedy scan. Walk left to right, planting wherever the plot and both neighbors are empty. Let's write it in Java.", V([A], None, [P("i", 0, 0, "blue")], (L, [1])), C("Today's topic", "Greedy scan", "Plant when plot and", "both neighbors are empty."))],
 [(1, 2, "Class Solution, with a method that takes the flowerbed f and the number n of flowers to plant.", V([A], None, None, (L, [1]))),
  (3, None, "Loop with i over every plot of the flowerbed.", V([A], {"0": "blue"}, [P("i", 0, 0, "blue")], (L, [1]))),
  (4, None, "p is the plot before i. At the left edge there is none, so we use zero.", V([A], {"1": "blue", "0": "dim"}, [P("i", 1, 0, "blue"), P("p", 0, 0, "dim")], (L, [1]))),
  (5, None, "q is the plot after i. At the right edge we use zero again.", V([A], {"2": "blue", "3": "dim"}, [P("i", 2, 0, "blue"), P("q", 3, 0, "dim")], (L, [1]))),
  (6, None, "If the plot and both neighbors add up to zero, all three are empty, so planting is allowed.", V([A], {"2": "green", "1": "blue", "3": "blue"}, [P("i", 2, 0, "green")], (L, [1]))),
  (7, 8, "Plant it by setting f at i to one, and n goes down by one.", V([[1, 0, 1, 0, 1]], {"2": "green"}, [P("i", 2, 0, "green")], (L, [0]))),
  (9, 10, "The braces close the if and the loop. The plot is now one, so the next plot is blocked.", V([[1, 0, 1, 0, 1]], {"2": "green", "3": "coral"}, [P("i", 3, 0, "coral")], (L, [0]))),
  (11, 13, "If n is zero or less, we planted enough, so return true. The last braces close the method and the class.", V([[1, 0, 1, 0, 1]], {"2": "green"}, None, (L, [0])))],
 [(4, "i = 1   p = 1   blocked", "Trace one, zero, zero, zero, one with n equal to one. At index one the plot before is a one, so it is blocked.", V([A], {"1": "coral", "0": "blue"}, [P("i", 1, 0, "coral")], (L, [1]))),
  (7, "i = 2   p = 0   q = 0   plant", "At index two, the plot and both neighbors are zero. We plant, and n drops to zero.", V([[1, 0, 1, 0, 1]], {"2": "green"}, [P("i", 2, 0, "green")], (L, [0]))),
  (6, "i = 3   p = 1   blocked", "At index three the plot before is now one, so it is blocked.", V([[1, 0, 1, 0, 1]], {"3": "coral", "2": "blue"}, [P("i", 3, 0, "coral")], (L, [0]))),
  (11, "n = 0   return true", "We return whether n is zero or less. It is zero, so the answer is true.", V([[1, 0, 1, 0, 1]], {"2": "green"}, None, (L, [0])))],
 ("Time is order n, one pass over the flowerbed. Space is order one, because we only change the array in place.", ["Time  O(n)", "Space  O(1)"]))
