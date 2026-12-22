import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from epgen import *

# ---- 65 First Unique Character in a String
S = ["a", "a", "b", "d", "b"]
Z = ["a:0", "b:0", "d:0"]
F = ["a:2", "b:2", "d:1"]
ep(65, 387, "First Unique Character", "Count array", "Q65FirstUnique.java",
 [("LeetCode three eighty-seven, First Unique Character. Return the index of the first character that appears only once, or minus one if none.", V([S]), C("LeetCode 387", "First Unique Character", "Find the first letter that", "appears only once.")),
  ("Take a, a, b, d, b. The letters a and b repeat, but d appears only once, at index three. So the answer is index three, the first unique letter.", V([S], {"3": "coral"}), C("Example", '"aabdb"', "->  3")),
  ("Today's topic is the count array. Pass one counts every letter, and pass two finds the first letter whose count is one. Let's write it in Java.", V([S], None, None, ("count", F)), C("Today's topic", "Count array", "Pass 1: count letters.", "Pass 2: first count of 1."))],
 [(1, 2, "A method takes the string s and returns the index of the first letter that is unique.", V([S])),
  (3, None, "Make an array of twenty-six counters, one for each lowercase letter, all starting at zero.", V([S], None, None, ("count", Z))),
  (4, None, "Loop over every character c in the string, using the method toCharArray.", V([S], {"0": "blue"}, [P("c", 0, 0, "blue")], ("count", Z))),
  (5, 6, "Subtract a from c to get its slot, and add one to that counter. Then the loop closes.", V([S], {"0": "blue", "a0": "coral"}, [P("c", 0, 0, "blue")], ("count", ["a:1", "b:0", "d:0"]))),
  (7, None, "The second pass loops over the string again, by index, so we respect the original order.", V([S], None, [P("i", 0, 0, "blue")], ("count", F))),
  (8, None, "If the count of this letter is exactly one, then it never repeats.", V([S], {"3": "coral", "a2": "coral"}, [P("i", 3, 0, "blue")], ("count", F))),
  (9, 10, "Return its index i right away, because it is the first such letter. Then the loop closes.", V([S], {"3": "green", "a2": "green"}, [P("i", 3, 0, "blue")], ("count", F))),
  (11, None, "If the loop ends with no winner, return minus one.", V([S], {"0": "dim", "1": "dim", "2": "dim", "3": "dim", "4": "dim"}, None, ("count", F))),
  (12, 13, "Close the method and the class. Two simple passes, and no hash map needed.", None)],
 [(5, "count: a 2   b 2   d 1", "Let's trace a, a, b, d, b. After pass one, the counts are a two, b two, and d one.", V([S], None, None, ("count", F))),
  (8, "i = 0   count of a = 2", "Pass two starts. Index zero is a, and its count is two, so we skip it.", V([S], {"0": "blue", "a0": "blue"}, [P("i", 0, 0, "blue")], ("count", F))),
  (8, "i = 2   count of b = 2", "Index one is a again, skipped. Index two is b, and its count is two, so skipped too.", V([S], {"0": "dim", "1": "dim", "2": "blue", "a1": "blue"}, [P("i", 2, 0, "blue")], ("count", F))),
  (9, "i = 3   count of d = 1   return 3", "Index three is d, and its count is one. We return three, and that is the answer.", V([S], {"0": "dim", "1": "dim", "2": "dim", "3": "green", "a2": "green"}, [P("i", 3, 0, "blue")], ("count", F)))],
 ("Time is order n, because we make two passes over the string. Space is order one, because the counter array always has twenty-six slots.", ["Time  O(n)", "Space  O(1)"]))
