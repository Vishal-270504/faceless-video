import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from epgen import *

# ---- 52 Move Zeroes
A = [0, 1, 0, 3, 12]
ep(52, 283, "Move Zeroes", "Write pointer", "Q52MoveZeroes.java",
 [("LeetCode two eighty-three, Move Zeroes. Given an array, move every zero to the end, and keep the other numbers in their original order. You must do it in place.", V([A]), C("LeetCode 283", "Move Zeroes", "Move all 0s to the end.", "Keep the other order. In place.")),
  ("Take zero, one, zero, three, twelve. The answer is one, three, twelve, zero, zero. And no second array is allowed.", V([A], {"0": "coral", "2": "coral"}), C("Example", "[0, 1, 0, 3, 12]", "->  [1, 3, 12, 0, 0]")),
  ("Today's topic is the write pointer. One pointer reads every number, and a second pointer marks where the next non-zero number belongs. Let's write it in Java.", V([A], None, [P("i", 0, 0, "blue"), P("w", 0)]), C("Today's topic", "Write pointer", "i reads every number.", "w marks the next slot."))],
 [(1, 2, "Class Solution, and a method that changes nums in place, so it returns nothing.", None),
  (3, None, "w is the write pointer. It marks where the next non-zero number will go, and it starts at zero.", V([A], None, [P("w", 0)])),
  (4, None, "Loop with i, the read pointer, over every position of nums.", V([A], {"0": "blue"}, [P("i", 0, 0, "blue"), P("w", 0)])),
  (5, None, "If nums at i is not zero, this number must be kept, so we bring it forward.", V([A], {"1": "blue"}, [P("i", 1, 0, "blue"), P("w", 0)])),
  (6, None, "First save nums at w in a temporary variable called t.", None),
  (7, None, "Copy nums at i into the write spot.", None),
  (8, None, "Then put the old value back at i. That is a swap, so zeros drift to the right.", V([[1, 0, 0, 3, 12]], {"0": "green"}, [P("i", 1, 0, "blue"), P("w", 0)])),
  (9, 11, "Move w one step right, ready for the next number. The braces then close the if and the loop.", V([[1, 0, 0, 3, 12]], None, [P("i", 1, 0, "blue"), P("w", 1)])),
  (12, 13, "Close the method and the class. No extra array, just two pointers.", None)],
 [(4, "w = 0   i = 0", "Let's trace zero, one, zero, three, twelve. Both pointers start at index zero.", V([A], None, [P("i", 0, 0, "blue"), P("w", 0)])),
  (8, "i = 1   w = 0   swap", "At index one we find a one. It swaps into the write spot, and w moves up.", V([[1, 0, 0, 3, 12]], {"0": "green"}, [P("i", 1, 0, "blue"), P("w", 1)])),
  (8, "i = 3   w = 1   swap", "We skip the zero at index two. The three at index three swaps into index one.", V([[1, 3, 0, 0, 12]], {"1": "green"}, [P("i", 3, 0, "blue"), P("w", 2)])),
  (8, "i = 4   w = 2   swap", "The twelve swaps into index two. All the zeros are now at the end.", V([[1, 3, 12, 0, 0]], {"0": "green", "1": "green", "2": "green", "3": "dim", "4": "dim"}, [P("i", 4, 0, "blue"), P("w", 3)]))],
 ("Time is order n, a single pass. Space is order one, because we only use two pointers.", ["Time  O(n)", "Space  O(1)"]))

