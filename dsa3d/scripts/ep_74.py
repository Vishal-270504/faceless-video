import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

# ---- 74 Contains Duplicate II
A = [1, 2, 3, 1]
L = "last"
ep(74, 219, "Contains Duplicate II", "Hash map of last index", "Q74ContainsDuplicateII.java",
 [("LeetCode two nineteen, Contains Duplicate Two. Given nums and k, return true if a value appears twice, at most k positions apart.", V([A]), C("LeetCode 219", "Contains Duplicate II", "Equal values at most", "k positions apart?")),
  ("Take one, two, three, one, with k equal to three. The two ones sit at index zero and index three. The distance is three, so the answer is true.", V([A], {"0": "coral", "3": "coral"}), C("Example", "[1, 2, 3, 1], k = 3", "->  true")),
  ("Today's topic is a hash map of last positions. We remember each number's last index, so one lookup gives the distance. Let's write it in Java.", V([A], None, None, (L, ["1:0", "2:1"])), C("Today's topic", "Hash map of last index", "value -> last index.", "One lookup = distance."))],
 [(1, 2, "Class Solution, with a method that takes the array and k, and returns true or false.", V([A])),
  (3, None, "A hash map called last. Its key is a number, and its value is the last index where we saw that number. It starts empty.", V([A], None, None, (L, ["-"]))),
  (4, None, "Loop with i over every index of the array, from left to right.", V([A], {"0": "blue"}, [P("i", 0, 0, "blue")], (L, ["-"]))),
  (5, None, "Ask the map for the last index of the current number, and call it j. It is null when we have not seen this number before.", V([A], {"3": "blue"}, [P("i", 3, 0, "blue")], (L, ["1:0", "2:1", "3:2"]))),
  (6, 7, "If we have seen it, and the gap i minus j is at most k, two equal numbers are close enough, so return true right away.", V([A], {"0": "coral", "3": "coral"}, [P("i", 3, 0, "blue"), P("j", 0, 0, "coral")], (L, ["1:0", "2:1", "3:2"]))),
  (8, 9, "Otherwise record the current index as the last index of this number, replacing any older one. The brace ends the loop.", V([A], {"1": "blue"}, [P("i", 1, 0, "blue")], (L, ["1:0", "2:1"]))),
  (10, 12, "After the loop no close pair was found, so return false. The last braces close the method and the class.", V([A], {"0": "dim", "1": "dim", "2": "dim", "3": "dim"}, None, (L, ["1:0", "2:1", "3:2"])))],
 [(8, "i = 0   x = 1   j = none", "Trace one, two, three, one with k equal to three. At the first three indexes each number is new, so we just store its position in the map.", V([A], {"0": "blue", "1": "blue", "2": "blue"}, [P("i", 2, 0, "blue")], (L, ["1:0", "2:1", "3:2"]))),
  (5, "i = 3   x = 1   j = 0", "At index three the number is one again. The map says the last one was at index zero, so j is zero.", V([A], {"3": "blue", "0": "coral"}, [P("i", 3, 0, "blue"), P("j", 0, 0, "coral")], (L, ["1:0", "2:1", "3:2"]))),
  (7, "i - j = 3   k = 3   true", "The gap is three minus zero, which is three. Three is at most k, so we return true.", V([A], {"3": "green", "0": "green"}, [P("i", 3, 0, "green"), P("j", 0, 0, "green")], (L, ["1:0", "2:1", "3:2"])))],
 ("Time is order n, one pass with fast map lookups. Space is order n, because the map can hold every number in the array.", ["Time  O(n)", "Space  O(n)"]))
