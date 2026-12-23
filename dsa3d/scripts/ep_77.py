import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

# ---- 77 Find All Numbers Disappeared in an Array
A = [4, 3, 2, 7, 8, 2, 3, 1]
M = [-4, -3, -2, -7, 8, 2, -3, -1]
L = "res"
ep(77, 448, "Find All Numbers Disappeared in an Array", "Mark by negating", "Q77FindDisappeared.java",
 [("LeetCode four forty-eight, Find All Numbers Disappeared in an Array. Given n numbers from one to n, return every number in that range that is missing.", V([A]), C("LeetCode 448", "Disappeared Numbers", "Values are 1 to n.", "Which ones are missing?")),
  ("Take four, three, two, seven, eight, two, three, one. The numbers five and six never show up, so the answer is five and six.", V([A], {"4": "coral", "5": "coral"}), C("Example", "[4,3,2,7,8,2,3,1]", "->  [5, 6]")),
  ("Today's topic is marking by negating. Value v flips index v minus one to negative. Still positive means missing. Let's write it in Java.", V([A], None, None, (L, ["-"])), C("Today's topic", "Mark by negating", "Value v marks index v-1.", "Still positive = missing."))],
 [(1, 2, "Class Solution, with a method that takes the array a and returns a list of the missing numbers.", V([A])),
  (3, None, "res is the result list, empty for now. We will add the missing numbers to it at the end.", V([A], None, None, (L, ["-"]))),
  (4, None, "First pass. Loop over every number x in the array.", V([A], {"0": "blue"}, [P("x", 0, 0, "blue")])),
  (5, None, "Take the absolute value of x, because it may already be flipped, and subtract one. That is the index i that this value points to.", V([A], {"0": "blue", "3": "coral"}, [P("x", 0, 0, "blue"), P("i", 3, 0, "coral")])),
  (6, 7, "If the number at index i is still positive, make it negative. The sign is our mark that value i plus one exists. The brace ends the loop.", V([[4, 3, 2, -7, 8, 2, 3, 1]], {"3": "coral"}, [P("i", 3, 0, "coral")])),
  (8, 9, "Second pass, over every index i. If a number is still positive, nothing ever pointed at it, so the value i plus one is missing, and we add it.", V(M, {"4": "coral", "5": "coral"}, [P("i", 4, 0, "blue")], (L, [5]))),
  (10, 12, "Return the list. The last braces close the method and the class.", V(M, {"4": "green", "5": "green"}, None, (L, [5, 6])))],
 [(6, "x = 4   mark index 3", "Trace the example. Four flips index three negative. Then three flips index two, and two flips index one.", V([[4, -3, -2, -7, 8, 2, 3, 1]], {"1": "coral", "2": "coral", "3": "coral"}, [P("x", 2, 0, "blue")])),
  (6, "all marks done", "Seven, eight and one flip indexes six, seven and zero. The repeats find a mark already there. Only indexes four and five stay positive.", V(M, {"4": "blue", "5": "blue"})),
  (9, "i = 4   add 5", "The scan finds a positive eight at index four, so five never appeared and goes in the list.", V(M, {"4": "green"}, [P("i", 4, 0, "blue")], (L, [5]))),
  (9, "i = 5   add 6", "Index five holds a positive two, so six is added too. The answer is five and six.", V(M, {"4": "green", "5": "green"}, [P("i", 5, 0, "blue")], (L, [5, 6])))],
 ("Time is order n, two simple passes. Space is order one, not counting the answer list, because we reuse the input array as our marks.", ["Time  O(n)", "Space  O(1) extra"]))
