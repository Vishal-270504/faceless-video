import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

# ---- 73 Isomorphic Strings
S = ["e", "g", "g"]; T = ["a", "d", "d"]
G = [S, T]
L = "a b"
def hs(*ks): return {k: "blue" for k in ks}
ep(73, 205, "Isomorphic Strings", "Two lookup tables", "Q73Isomorphic.java",
 [("LeetCode two oh five, Isomorphic Strings. Can we replace letters in s to get t, each letter mapping to one letter, with no two sharing?", V(G), C("LeetCode 205", "Isomorphic Strings", "Replace letters of s", "to get t, one to one.")),
  ("Take egg and add. The letter e becomes a, and g becomes d, so it works. But foo and bar fail, because o would need to become both a and r.", V(G, {"0,0": "coral", "1,0": "coral", "0,1": "coral", "1,1": "coral"}), C("Example", "egg, add  ->  true", "foo, bar  ->  false")),
  ("Today's topic is two lookup tables. We remember where each letter was last seen. Matching letters must have matching memories. Let's write it in Java.", V(G, None, None, (L, [0, 0])), C("Today's topic", "Two lookup tables", "Where was each letter", "last seen, in s and in t?"))],
 [(1, 2, "Class Solution, with a method that takes the strings s and t and returns true or false.", V(G)),
  (3, None, "Two arrays of two fifty-six slots: a for letters of s, b for letters of t. Each holds its letter's last position, zero meaning never.", V(G, None, None, (L, [0, 0]))),
  (4, None, "Loop over every position i in the strings.", V(G, hs("0,0", "1,0"), None, (L, [0, 0]))),
  (5, None, "Read the letter x from s and the letter y from t at this position.", V(G, hs("0,1", "1,1"), None, (L, [0, 0]))),
  (6, None, "If the memories of x and y differ, the pairing is inconsistent, so return false.", V(G, {"0,2": "coral", "1,2": "coral"}, None, (L, [2, 2]))),
  (7, None, "Otherwise remember x was last seen here, storing i plus one so zero still means never seen.", V(G, hs("0,1"), None, (L, [2, 0]))),
  (8, 9, "Do the same for y in table b. The brace then ends the loop.", V(G, hs("1,1"), None, (L, [2, 2]))),
  (10, 12, "If every pair was consistent, return true. The last braces close the method and the class.", V(G, {"0,0": "green", "0,1": "green", "0,2": "green", "1,0": "green", "1,1": "green", "1,2": "green"}))],
 [(8, "i = 0   x = e   y = a", "Trace egg and add. At position zero, e and a are both new, so memories match. We store one for both.", V(G, {"0,0": "blue", "1,0": "blue"}, None, (L, [0, 0]))),
  (8, "i = 1   x = g   y = d", "At position one, g and d are both new, so they match. We store two for both.", V(G, {"0,1": "blue", "1,1": "blue", "0,0": "green", "1,0": "green"}, None, (L, [0, 0]))),
  (8, "i = 2   x = g   y = d", "At position two, g and d were both last seen at two. The memories match.", V(G, {"0,2": "blue", "1,2": "blue", "0,0": "green", "1,0": "green", "0,1": "green", "1,1": "green"}, None, (L, [2, 2]))),
  (10, "all pairs ok   return true", "No mismatch, so we return true. Egg and add are isomorphic.", V(G, {"0,0": "green", "0,1": "green", "0,2": "green", "1,0": "green", "1,1": "green", "1,2": "green"}, None, (L, [2, 2])))],
 ("Time is order n, one pass over the strings. Space is order one, because the two tables have a fixed size of two fifty-six.", ["Time  O(n)", "Space  O(1)"]))
