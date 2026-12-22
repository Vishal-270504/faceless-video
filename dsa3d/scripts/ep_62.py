import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

A = [1, 2, 3, 0, 0, 0]
B = ("nums2", [2, 5, 6])
ep(62, 88, "Merge Sorted Array", "Merge from the back", "Q62MergeSortedArray.java",
 [("LeetCode eighty-eight, Merge Sorted Array. You get two sorted arrays, and the first has empty room at its end. Merge the second into it, still sorted.", V([A], None, None, B), C("LeetCode 88", "Merge Sorted Array", "a has empty room at its end.", "Merge b into a. In place.")),
  ("Take one, two, three with three empty slots, and two, five, six. The merged result is one, two, two, three, five, six, still in sorted order.", V([A], {"3": "coral", "4": "coral", "5": "coral"}, None, B), C("Example", "a = [1, 2, 3, 0, 0, 0]", "b = [2, 5, 6]", "->  [1, 2, 2, 3, 5, 6]")),
  ("Today's topic is merging from the back. Filling from the front would overwrite numbers we need, so we place the biggest first. Let's write it in Java.", V([A], None, [P("i", 2, 0, "blue"), P("k", 5, 0, "coral")], B), C("Today's topic", "Merge from the back", "Biggest number first.", "Fill a from its end."))],
 [(1, 2, "Class Solution, and merge. Array a holds m real numbers plus room, and array b holds n numbers.", None),
  (3, None, "i is the last real number of a, j is the last of b, and k is the very last slot of a.", V([A], {"2": "blue"}, [P("i", 2, 0, "blue"), P("k", 5, 0, "coral")], B)),
  (4, None, "Loop while j is not negative, meaning b still has numbers to place.", V([A], None, [P("i", 2, 0, "blue"), P("k", 5, 0, "coral")], B)),
  (5, None, "If a still has numbers, and a at i beats b at j, then a at i is the biggest number left.", V([A], {"2": "blue", "a2": "blue"}, [P("i", 2, 0, "blue"), P("k", 5, 0, "coral")], B)),
  (6, None, "So write a at i into slot k, then step both k and i one place to the left.", V([[1, 2, 3, 3, 0, 0]], {"3": "green"}, [P("i", 1, 0, "blue"), P("k", 2, 0, "coral")], B)),
  (7, None, "Otherwise, b at j is the biggest number left.", V([A], {"a2": "blue"}, [P("i", 2, 0, "blue"), P("k", 5, 0, "coral")], B)),
  (8, 9, "Write b at j into slot k, then step j and k left. The brace closes the loop.", V([[1, 2, 3, 0, 0, 6]], {"5": "green", "a2": "dim"}, [P("i", 2, 0, "blue"), P("k", 4, 0, "coral")], B)),
  (10, 11, "Close the method and the class. Nothing is returned, because a was changed in place.", None)],
 [(4, "i = 2   j = 2   k = 5", "Compare three from a with six from b. Six is bigger, so six goes into the last slot.", V([[1, 2, 3, 0, 0, 6]], {"5": "green", "a2": "dim"}, [P("i", 2, 0, "blue"), P("k", 4, 0, "coral")], B)),
  (8, "i = 2   j = 1   k = 4", "Next, three against five. Five wins, so it goes into slot four.", V([[1, 2, 3, 0, 5, 6]], {"4": "green", "5": "green", "a1": "dim"}, [P("i", 2, 0, "blue"), P("k", 3, 0, "coral")], B)),
  (6, "i = 2   j = 0   k = 3", "Now three against two. Three is bigger and comes from a, so it moves to slot three.", V([[1, 2, 3, 3, 5, 6]], {"3": "green", "4": "green", "5": "green"}, [P("i", 1, 0, "blue"), P("k", 2, 0, "coral")], B)),
  (8, "i = 1   j = -1   done", "Two against two is not a win for a, so b goes in. Now j is negative and the loop stops. The array is sorted.", V([[1, 2, 2, 3, 5, 6]], {"0": "green", "1": "green", "2": "green", "3": "green", "4": "green", "5": "green"}, [P("k", 1, 0, "coral")], B))],
 ("Time is order m plus n, because each number is placed once. Space is order one, because we write directly into array a.", ["Time  O(m + n)", "Space  O(1)"]))
