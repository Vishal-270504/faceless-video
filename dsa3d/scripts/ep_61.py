import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

A = [1, 1, 2, 2, 3]
ep(61, 26, "Remove Duplicates Sorted", "Slow and fast pointers", "Q61RemoveDuplicates.java",
 [("LeetCode twenty-six, Remove Duplicates from Sorted Array. Remove duplicates from a sorted array in place, so each value appears once, and return the count.", V([A]), C("LeetCode 26", "Remove Duplicates", "Sorted array. Keep each value once.", "In place. Return the count.")),
  ("Take one, one, two, two, three. The answer is three, and the array now starts with one, two, three. What comes after does not matter.", V([A], {"1": "coral", "3": "coral"}), C("Example", "[1, 1, 2, 2, 3]", "->  3,  [1, 2, 3, _, _]")),
  ("Today's topic is slow and fast pointers. The fast one reads every number, and the slow one marks where the next unique value goes. Let's write it in Java.", V([A], None, [P("i", 1, 0, "blue"), P("w", 1)]), C("Today's topic", "Slow and fast pointers", "i reads every number.", "w marks the next slot."))],
 [(1, 2, "Class Solution, and a method that edits nums in place and returns the count.", None),
  (3, None, "w is the slow pointer, the next free slot. It starts at one, because the first number is always unique.", V([A], {"0": "green"}, [P("w", 1)])),
  (4, None, "Loop with i, the fast pointer, from index one across the rest of the array.", V([A], {"1": "blue"}, [P("i", 1, 0, "blue"), P("w", 1)])),
  (5, None, "The array is sorted, so a new value is simply one that differs from the last value we kept.", V([A], {"1": "coral", "0": "green"}, [P("i", 1, 0, "blue"), P("w", 1)])),
  (6, None, "Copy this new value into slot w, the next place in our clean prefix.", V([[1, 2, 2, 2, 3]], {"1": "green"}, [P("i", 2, 0, "blue"), P("w", 1)])),
  (7, None, "Then move w one step right, so the clean prefix grows by one.", V([[1, 2, 2, 2, 3]], {"0": "green", "1": "green"}, [P("i", 2, 0, "blue"), P("w", 2)])),
  (8, 9, "The braces close the if and the loop. Duplicates are skipped, never copied.", None),
  (10, None, "Return w, which is exactly the count of unique values.", V([[1, 2, 3, 2, 3]], {"0": "green", "1": "green", "2": "green", "3": "dim", "4": "dim"}, None, ("w", [3]))),
  (11, 12, "Close the method and the class. No extra array, just two pointers.", None)],
 [(4, "w = 1   i = 1", "Trace one, one, two, two, three. The slow pointer w starts at one, and the fast pointer i starts at index one.", V([A], {"0": "green"}, [P("i", 1, 0, "blue"), P("w", 1)])),
  (5, "i = 1   same as last", "At index one the value is one, the same as the last kept value, so we skip it.", V([A], {"1": "coral", "0": "green"}, [P("i", 1, 0, "blue"), P("w", 1)])),
  (6, "i = 2   copy 2 to slot 1", "At index two we meet a two. It is new, so we copy it into slot one, and w moves to two.", V([[1, 2, 2, 2, 3]], {"1": "green"}, [P("i", 2, 0, "blue"), P("w", 2)])),
  (10, "i = 4   w = 3   return 3", "The two at index three is skipped. The three at index four is copied to slot two. We return three.", V([[1, 2, 3, 2, 3]], {"0": "green", "1": "green", "2": "green", "3": "dim", "4": "dim"}, [P("i", 4, 0, "blue"), P("w", 3)], ("w", [3])))],
 ("Time is order n, because i makes a single pass. Space is order one, because we edit the array in place with two pointers.", ["Time  O(n)", "Space  O(1)"]))
