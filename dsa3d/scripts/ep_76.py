import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

# ---- 76 Third Maximum Number
A = [2, 2, 3, 1]
L = "a b c"
ep(76, 414, "Third Maximum Number", "Track the top three", "Q76ThirdMax.java",
 [("LeetCode four fourteen, Third Maximum Number. Return the third largest distinct number in an array, or the largest if there are fewer than three.", V([A]), C("LeetCode 414", "Third Maximum Number", "Third largest distinct.", "Fewer than 3? Return max.")),
  ("Take two, two, three, one. The distinct numbers are three, two and one, so the third largest is one. The repeated two counts only once.", V([A], {"3": "coral"}), C("Example", "[2, 2, 3, 1]", "->  1")),
  ("Today's topic is tracking the top three. Three variables hold the first, second and third largest, updated in one pass. Let's write it in Java.", V([A], None, None, (L, ["-", "-", "-"])), C("Today's topic", "Track the top three", "a = largest, b = second,", "c = third. One pass."))],
 [(1, 2, "Class Solution, with a method that takes nums and returns the third largest distinct number.", V([A])),
  (3, None, "Three long variables a, b and c start at the smallest possible value, which means nothing is stored yet.", V([A], None, None, (L, ["-", "-", "-"]))),
  (4, None, "Loop over every number x in the array.", V([A], {"0": "blue"}, [P("x", 0, 0, "blue")], (L, ["-", "-", "-"]))),
  (5, 6, "If x already equals a, b or c, it is a repeat. Repeats must not count twice, so we continue.", V([A], {"1": "dim"}, [P("x", 1, 0, "blue")], (L, [2, "-", "-"]))),
  (7, None, "If x beats a, it becomes the largest. The old a becomes b, the old b becomes c, and a takes x.", V([A], {"2": "green"}, [P("x", 2, 0, "blue")], (L, [3, 2, "-"]))),
  (8, None, "Else if x beats b, it is the new second. The old second drops to third, and b takes x.", V([A], {"2": "blue"}, [P("x", 2, 0, "blue")], (L, [3, 2, "-"]))),
  (9, 10, "Else if x beats c, it is the new third, so c takes x. The brace closes the loop.", V([A], {"3": "green"}, [P("x", 3, 0, "blue")], (L, [3, 2, 1]))),
  (11, 13, "If c was never filled, there is no third distinct number, so return a. Otherwise return c. Then the braces close the method and class.", V([A], {"3": "green"}, None, (L, [3, 2, 1])))],
 [(7, "x = 2   a = 2   b = none", "Trace two, two, three, one. The first two beats nothing stored, so it becomes a.", V([A], {"0": "green"}, [P("x", 0, 0, "blue")], (L, [2, "-", "-"]))),
  (6, "x = 2   skip", "The second two equals a, so it is a repeat, and we skip it.", V([A], {"1": "dim", "0": "green"}, [P("x", 1, 0, "blue")], (L, [2, "-", "-"]))),
  (7, "x = 3   a = 3   b = 2", "The three beats a. So the old a becomes b, and a becomes three.", V([A], {"2": "green", "0": "dim", "1": "dim"}, [P("x", 2, 0, "blue")], (L, [3, 2, "-"]))),
  (9, "x = 1   c = 1   return 1", "The one beats only c, so c becomes one. All three slots are filled, so we return c, which is one.", V([A], {"3": "green"}, [P("x", 3, 0, "blue")], (L, [3, 2, 1])))],
 ("Time is order n, one pass. Space is order one, since we keep only three variables, and sorting is never needed.", ["Time  O(n)", "Space  O(1)"]))
