import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

# ---- 80 Maximum Average Subarray I
A = [1, 12, -5, -6, 50, 3]
L = "sum best"
W1 = {"0": "blue", "1": "blue", "2": "blue", "3": "blue"}
W2 = {"1": "blue", "2": "blue", "3": "blue", "4": "blue"}
W3 = {"2": "blue", "3": "blue", "4": "blue", "5": "blue"}
ep(80, 643, "Maximum Average Subarray I", "Sliding window sum", "Q80MaxAverage.java",
 [("LeetCode six forty-three, Maximum Average Subarray One. Find the contiguous subarray of length k with the largest average, and return that average.", V([A]), C("LeetCode 643", "Max Average Subarray I", "Window of length k,", "largest average.")),
  ("Take one, twelve, minus five, minus six, fifty, three, with k four. The best window adds to fifty-one, an average of twelve point seven five.", V([A], {"1": "green", "2": "green", "3": "green", "4": "green"}), C("Example", "k = 4", "->  12.75")),
  ("Today's topic is a sliding window sum. We slide the window by adding the new number and removing the old one. Let's write it in Java.", V([A], W1, None, (L, [2, 2])), C("Today's topic", "Sliding window sum", "Add the new number,", "drop the old one."))],
 [(1, 2, "Class Solution, with a method that takes the array a and the window size k, and returns a double.", V([A])),
  (3, None, "sum will hold the total of the current window. It starts at zero.", V([A], None, None, (L, [0, "-"]))),
  (4, None, "Add up the first k numbers. That gives the sum of the very first window.", V([A], W1, None, (L, [2, "-"]))),
  (5, None, "Record that first sum as best. We compare sums, because dividing by k later does not change which window wins.", V([A], W1, None, (L, [2, 2]))),
  (6, None, "Now slide. Loop with i from k to the end, so i is the new number entering the window.", V([A], {"1": "blue", "2": "blue", "3": "blue", "4": "coral"}, [P("i", 4, 0, "coral")], (L, [2, 2]))),
  (7, None, "Add the new number a at i, and subtract the number that just left, a at i minus k. One step updates the whole sum.", V([A], W2, [P("i", 4, 0, "blue")], (L, [51, 2]))),
  (8, 9, "If this sum beats best, keep it. The brace ends the loop.", V([A], {**W2, "a1": "green"}, [P("i", 4, 0, "blue")], (L, [51, 51]))),
  (10, 12, "Return best as a double, divided by k, to get the average. The last braces close the method and the class.", V([A], {"1": "green", "2": "green", "3": "green", "4": "green"}, None, (L, [51, 51])))],
 [(4, "first window   sum = 2   best = 2", "Trace with k equal to four. The first window is one, twelve, minus five, minus six, and it adds up to two. So best is two.", V([A], W1, None, (L, [2, 2]))),
  (7, "i = 4   sum = 51   best = 51", "Slide right. Fifty enters and one leaves, so the sum grows by forty-nine, to fifty-one. That beats best.", V([A], W2, [P("i", 4, 0, "blue")], (L, [51, 51]))),
  (7, "i = 5   sum = 42   best = 51", "Slide again. Three enters and twelve leaves, so the sum drops to forty-two. Best stays fifty-one.", V([A], W3, [P("i", 5, 0, "blue")], (L, [42, 51]))),
  (10, "51 / 4 = 12.75", "Return fifty-one divided by four, which is twelve point seven five. That is the best average.", V([A], {"1": "green", "2": "green", "3": "green", "4": "green"}, None, (L, [42, 51])))],
 ("Time is order n, each number enters and leaves the window once. Space is order one, because we keep only two sums.", ["Time  O(n)", "Space  O(1)"]))
