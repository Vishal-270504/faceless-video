import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from epgen import *

# ---- 66 Squares of a Sorted Array
N = [-4, -1, 0, 3, 10]
SQ = [16, 1, 0, 9, 100]
E5 = ["-", "-", "-", "-", "-"]
ep(66, 977, "Squares of a Sorted Array", "Two pointers fill from the back", "Q66SortedSquares.java",
 [("LeetCode nine seventy-seven, Squares of a Sorted Array. You get an array sorted in increasing order. Return the squares of each number, also sorted.", V([N]), C("LeetCode 977", "Squares of a Sorted Array", "Sorted input, square each,", "return sorted again.")),
  ("Take minus four, minus one, zero, three, ten. Squared they are sixteen, one, zero, nine, one hundred. Sorted, it is zero, one, nine, sixteen, one hundred.", V([SQ], {"0": "coral", "4": "coral"}, None, None, True), C("Example", "[-4, -1, 0, 3, 10]", "->  [0, 1, 9, 16, 100]")),
  ("Today's topic is two pointers that fill from the back. The biggest square always sits at one of the two ends, so we place it last. Let's write it in Java.", V([SQ], None, [P("l", 0, 0, "blue"), P("r", 4, 0, "blue")], None, True), C("Today's topic", "Fill from the back", "Biggest square is at an end.", "l and r pick it, k places it."))],
 [(1, 2, "A method takes the sorted array nums and returns a new array of squares.", V([SQ], None, None, None, True)),
  (3, None, "Keep the length n, with a left pointer l at the start and a right pointer r at the end.", V([SQ], None, [P("l", 0, 0, "blue"), P("r", 4, 0, "blue")], None, True)),
  (4, None, "Create the result array res with the same size, to be filled from the back.", V([SQ], None, [P("l", 0, 0, "blue"), P("r", 4, 0, "blue")], ("res", E5), True)),
  (5, None, "Loop with k from the last slot down to zero, so we place the biggest square first.", V([SQ], {"a4": "blue"}, [P("l", 0, 0, "blue"), P("r", 4, 0, "blue")], ("res", E5), True)),
  (6, None, "Read the numbers at both ends into a and b. The largest square is at one of them.", V([SQ], {"0": "blue", "4": "blue", "a4": "blue"}, [P("l", 0, 0, "blue"), P("r", 4, 0, "blue")], ("res", E5), True)),
  (7, None, "Write the larger of the two squares into the slot k of res.", V([SQ], {"4": "coral", "a4": "green"}, [P("l", 0, 0, "blue"), P("r", 4, 0, "blue")], ("res", ["-", "-", "-", "-", 100]), True)),
  (8, 9, "If a squared is bigger, move l right, else move r left, so the used end is dropped. Then the loop closes.", V([SQ], {"4": "dim", "a4": "green"}, [P("l", 0, 0, "blue"), P("r", 3, 0, "blue")], ("res", ["-", "-", "-", "-", 100]), True)),
  (10, None, "After the loop, return res, which is now sorted.", V([SQ], {"a0": "green", "a1": "green", "a2": "green", "a3": "green", "a4": "green"}, None, ("res", [0, 1, 9, 16, 100]), True)),
  (11, 12, "Close the method and the class. One pass, and no sorting call needed.", None)],
 [(7, "k = 4   a = -4   b = 10   res 4 = 100", "Start with minus four and ten. Ten squared is one hundred, the bigger one, so it goes to the last slot, and r moves left.", V([SQ], {"4": "coral", "a4": "green"}, [P("l", 0, 0, "blue"), P("r", 4, 0, "blue")], ("res", ["-", "-", "-", "-", 100]), True)),
  (7, "k = 3   a = -4   b = 3   res 3 = 16", "Now minus four and three. Sixteen beats nine, so sixteen goes into the next slot, and l moves right.", V([SQ], {"4": "dim", "0": "coral", "a3": "green"}, [P("l", 0, 0, "blue"), P("r", 3, 0, "blue")], ("res", ["-", "-", "-", 16, 100]), True)),
  (8, "k = 1   l = 2   r = 2   res 2 = 9, res 1 = 1", "Then minus one and three give nine, and minus one and zero give one. Each time, the winning end moves inward.", V([SQ], {"0": "dim", "1": "dim", "3": "dim", "4": "dim", "2": "blue", "a1": "coral", "a2": "green"}, [P("l", 2, 0, "blue"), P("r", 2, 0, "blue")], ("res", ["-", 1, 9, 16, 100]), True)),
  (10, "res = 0, 1, 9, 16, 100", "Finally zero fills the first slot. The result is zero, one, nine, sixteen, one hundred.", V([SQ], {"a0": "green", "a1": "green", "a2": "green", "a3": "green", "a4": "green"}, None, ("res", [0, 1, 9, 16, 100]), True))],
 ("Time is order n, because each number is visited once and no sorting is needed. Space is order n, just for the result array.", ["Time  O(n)", "Space  O(n)  result"]))
