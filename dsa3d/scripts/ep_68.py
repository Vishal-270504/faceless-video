import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from epgen import *

# ---- 68 Longest Common Prefix
def W(n=(6, 4, 6)): return [list("flower"), list("flow"), list("flight")]
w = W()
def col(c, color, rows=(0, 1, 2)): return {f"{r},{c}": color for r in rows}
ep(68, 14, "Longest Common Prefix", "Column scan", "Q68CommonPrefix.java",
 [("LeetCode fourteen, Longest Common Prefix. Given an array of words, find the longest beginning that every word shares. If none, return an empty string.", V(w), C("LeetCode 14", "Longest Common Prefix", "Find the longest start", "shared by every word.")),
  ("Take flower, flow, and flight. All three start with f and l, but then they split apart, so the answer is f l.", V(w, {**col(0, "green"), **col(1, "green")}), C("Example", '["flower","flow","flight"]', "->  \"fl\"")),
  ("Today's topic is the column scan. We read the first word letter by letter, and check that every other word matches that column. Let's write it in Java.", V(w, col(0, "blue"), [P("c", 0, 0, "blue")]), C("Today's topic", "Column scan", "Check one column at a time.", "Stop at the first mismatch."))],
 [(1, 2, "Class Solution, with a method that takes an array of words and returns their longest shared beginning.", None),
  (3, None, "Loop over column c, the letter positions of the first word, because the prefix can never be longer than it.", V(w, col(0, "blue", (0,)), [P("c", 0, 0, "blue")])),
  (4, None, "Save the first word's letter at column c in ch. Every other word must show this same letter.", V(w, {"0,2": "coral"}, [P("c", 2, 0, "blue")])),
  (5, None, "Then loop over every word w, to compare its letter in this column.", V(w, {"1,2": "blue"}, [P("c", 2, 1, "blue")])),
  (6, 7, "Stop if this word is too short for column c, or if its letter at c is different from ch.", V(w, {"0,2": "coral", "2,2": "coral"}, [P("c", 2, 2, "blue")])),
  (8, None, "On a stop, return the first word cut at column c. Those letters before c are the common prefix.", V(w, {**col(0, "green"), **col(1, "green")}, [P("c", 2, 0, "blue")])),
  (9, None, "This brace ends the column loop. If every word matched, we simply move on to the next column.", V(w, col(1, "green"), [P("c", 1, 0, "blue")])),
  (10, 12, "If every column matched, the whole first word is the prefix, so return it. Then the braces close the method and the class.", None)],
 [(4, "c = 0   ch = f", "Trace flower, flow, flight. At column zero, ch is f, and all three words have an f, so we move on.", V(w, col(0, "green"), [P("c", 0, 0, "blue")])),
  (4, "c = 1   ch = l", "Column one holds an l in all three words, so the common prefix has grown to f l.", V(w, {**col(0, "green"), **col(1, "green")}, [P("c", 1, 0, "blue")])),
  (6, "c = 2   ch = o   w = flight", "At column two, ch is o. But flight has an i there, so this is a mismatch.", V(w, {**col(0, "dim"), **col(1, "dim"), "0,2": "coral", "2,2": "coral"}, [P("c", 2, 2, "blue")])),
  (8, "return  s[0] up to 2  =  fl", "So we return the first word up to column two. The answer is f l.", V(w, {**col(0, "green"), **col(1, "green"), "0,2": "dim", "1,2": "dim", "2,2": "dim"}, [P("c", 2, 0, "blue")]))],
 ("Time is order n times m, where n is the number of words and m is the shortest word length. Space is order one.", ["Time  O(n * m)", "Space  O(1)"]))
