import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from epgen import *

# ---- 70 Find Pivot Index
A = [1, 7, 3, 6, 5, 6]
L = "total, left"
ep(70, 724, "Find Pivot Index", "Prefix sum", "Q70PivotIndex.java",
 [("LeetCode seven twenty-four, Find Pivot Index. Find the index where the left sum equals the right sum. Return the leftmost one, or minus one if none.", V([A]), C("LeetCode 724", "Find Pivot Index", "Left sum == right sum.", "None? Return -1.")),
  ("Take one, seven, three, six, five, six. At index three, the left adds to eleven, and so does the right. The answer is three.", V([A], {"0": "blue", "1": "blue", "2": "blue", "3": "coral", "4": "blue", "5": "blue"}), C("Example", "[1, 7, 3, 6, 5, 6]", "->  3")),
  ("Today's topic is the prefix sum. Keep the total and a running left sum, so right is total minus left minus the current number. Let's write it in Java.", V([A], None, None, (L, [28, 0])), C("Today's topic", "Prefix sum", "right = total - left - x", "No second loop inside."))],
 [(1, 2, "Class Solution, with a method that takes the array nums and returns the pivot index.", None),
  (3, None, "Total will hold the sum of everything. Left is the sum of the numbers before the current index, and starts at zero.", V([A], None, None, (L, [0, 0]))),
  (4, None, "One quick loop adds every number into total, so we know the sum of the whole array.", V([A], {"a0": "green"}, None, (L, [28, 0]))),
  (5, None, "Now loop over each index i, and treat it as the possible pivot.", V([A], {"2": "blue"}, [P("i", 2, 0, "blue")], (L, [28, 8]))),
  (6, None, "The right sum is total minus left minus nums at i. If left equals it, both sides balance.", V([A], {"3": "coral"}, [P("i", 3, 0, "blue")], (L, [28, 11]))),
  (7, None, "In that case, return i, the first balanced index, which is the leftmost one.", V([A], {"3": "green"}, [P("i", 3, 0, "blue")], (L, [28, 11]))),
  (8, 9, "Otherwise add nums at i into left, ready for the next index. The brace ends the loop.", V([A], {"2": "blue"}, [P("i", 2, 0, "blue")], (L, [28, 11]))),
  (10, 12, "If no index balanced, return minus one. The braces close the method and the class.", None)],
 [(4, "total = 28   left = 0", "Trace one, seven, three, six, five, six. First we add everything up. The total is twenty eight.", V([A], {"a0": "green"}, None, (L, [28, 0]))),
  (6, "i = 2   left = 8   right = 17", "At index two, left is eight and right is twenty eight minus eight minus three, which is seventeen. No match.", V([A], {"2": "blue", "0": "dim", "1": "dim"}, [P("i", 2, 0, "blue")], (L, [28, 8]))),
  (6, "i = 3   left = 11   right = 11", "At index three, left is eleven, and right is twenty eight minus eleven minus six, also eleven. A match.", V([A], {"3": "coral", "0": "dim", "1": "dim", "2": "dim"}, [P("i", 3, 0, "blue")], (L, [28, 11]))),
  (7, "return 3", "The two sides balance, so we return index three. That is the pivot.", V([A], {"3": "green"}, [P("i", 3, 0, "blue")], (L, [28, 11])))],
 ("Time is order n, two quick passes over the array. Space is order one, only the total and left.", ["Time  O(n)", "Space  O(1)"]))
