import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

# ---- 78 Reshape the Matrix
G = [[1, 2], [3, 4]]
L = "new"
D = "-"
ep(78, 566, "Reshape the Matrix", "Flat index trick", "Q78Reshape.java",
 [("LeetCode five sixty-six, Reshape the Matrix. Rebuild a matrix with r rows and c columns, same reading order. If it cannot fit, return the original.", V(G), C("LeetCode 566", "Reshape the Matrix", "New shape r x c.", "Same reading order.")),
  ("Take a two by two grid with one, two, three, four. As one row of four columns it reads one, two, three, four. A shape of three by three cannot fit.", V(G, {"0,0": "coral", "0,1": "coral", "1,0": "coral", "1,1": "coral"}), C("Example", "[[1,2],[3,4]], r=1, c=4", "->  [[1,2,3,4]]")),
  ("Today's topic is a flat index trick. Number i sits at row i divided by the width, column i remainder width. Let's write it in Java.", V(G, None, None, (L, [D, D, D, D])), C("Today's topic", "Flat index", "row = i / width", "col = i % width"))],
 [(1, 2, "Class Solution, with a method that takes the matrix m and the new row and column counts, r and c.", V(G)),
  (3, None, "h is the height and w is the width of the old matrix. Their product is how many numbers it holds.", V(G, {"0,0": "blue", "0,1": "blue", "1,0": "blue", "1,1": "blue"})),
  (4, None, "If the old count h times w differs from the new count r times c, the numbers cannot fit, so return the original matrix.", V(G, {"0,0": "dim", "0,1": "dim", "1,0": "dim", "1,1": "dim"})),
  (5, None, "Otherwise make an empty result matrix res, with r rows and c columns.", V(G, None, None, (L, [D, D, D, D]))),
  (6, None, "Loop with a single index i over all h times w numbers, as if the matrix were one long line in reading order.", V(G, {"0,0": "blue"}, [P("i", 0, 0, "blue")], (L, [D, D, D, D]))),
  (7, None, "Number i of the old matrix is at row i divided by w, column i remainder w. It is copied to row i divided by c, column i remainder c in res.", V(G, {"1,0": "blue"}, [P("i", 0, 1, "blue")], (L, [1, 2, 3, D]))),
  (8, 10, "Return res. The last braces close the method and the class.", V(G, {"0,0": "green", "0,1": "green", "1,0": "green", "1,1": "green"}, None, (L, [1, 2, 3, 4])))],
 [(7, "i = 0   m[0][0] -> res[0][0]", "Trace a one by four result. At i zero, we read old row zero, column zero. One goes to new column zero.", V(G, {"0,0": "blue"}, [P("i", 0, 0, "blue")], (L, [1, D, D, D]))),
  (7, "i = 1   m[0][1] -> res[0][1]", "At i one, we read old row zero, column one, which is two. It goes to new column one.", V(G, {"0,1": "blue", "0,0": "green"}, [P("i", 1, 0, "blue")], (L, [1, 2, D, D]))),
  (7, "i = 2   m[1][0] -> res[0][2]", "At i two, two divided by the width is one, so we read old row one, column zero. That is three.", V(G, {"1,0": "blue", "0,0": "green", "0,1": "green"}, [P("i", 0, 1, "blue")], (L, [1, 2, 3, D]))),
  (7, "i = 3   m[1][1] -> res[0][3]", "At i three we read four from old row one, column one. The new row is one, two, three, four.", V(G, {"1,1": "blue", "0,0": "green", "0,1": "green", "1,0": "green"}, [P("i", 1, 1, "blue")], (L, [1, 2, 3, 4])))],
 ("Time is order r times c, since every number is copied once. Space is the same, for the new matrix.", ["Time  O(r*c)", "Space  O(r*c)"]))
