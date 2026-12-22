import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from epgen import *

# ---- 67 Is Subsequence
S = ["a", "b", "c"]
T = ["a", "h", "b", "g", "d", "c"]
G = {"0,0": "green", "1,0": "green"}
ep(67, 392, "Is Subsequence", "Two pointers", "Q67IsSubsequence.java",
 [("LeetCode three ninety-two, Is Subsequence. Given strings s and t, return true if deleting some letters of t, without reordering, gives s.", V([S, T]), C("LeetCode 392", "Is Subsequence", "Can s be made from t", "by deleting letters?")),
  ("Take s equals a, b, c, and t equals a, h, b, g, d, c. Delete h, g and d from t, and a, b, c remains, so the answer is true.", V([S, T], {"1,1": "coral", "1,3": "coral", "1,4": "coral"}), C("Example", 's = "abc"', 't = "ahbgdc"', "->  true")),
  ("Today's topic is two pointers. One pointer walks through t, and a second pointer waits at the next letter of s that we still need. Let's write it in Java.", V([S, T], None, [P("i", 0, 0, "blue"), P("c", 0, 1, "blue")]), C("Today's topic", "Two pointers", "c walks through t.", "i waits in s."))],
 [(1, 2, "A method takes the short string s and the long string t, and answers true or false for us.", V([S, T])),
  (3, None, "Pointer i marks the next letter of s we still need to find. It starts at zero. We also save the length of s in n.", V([S, T], {"0,0": "blue"}, [P("i", 0, 0, "blue")])),
  (4, None, "Walk through t from left to right, one letter at a time, calling the current letter c. We never go backwards.", V([S, T], {"0,0": "blue", "1,0": "blue"}, [P("i", 0, 0, "blue"), P("c", 0, 1, "blue")])),
  (5, 6, "First make sure i is still inside s. If c equals the needed letter, we matched it, so i moves forward. Then the loop closes.", V([S, T], {"0,0": "coral", "1,0": "coral"}, [P("i", 1, 0, "blue"), P("c", 0, 1, "blue")])),
  (7, None, "If i reached n, the length of s, then every letter of s was found in order inside t, so we return true.", V([S, T], {"0,0": "green", "0,1": "green", "0,2": "green", "1,0": "green", "1,2": "green", "1,5": "green"}, [P("i", 2, 0, "blue"), P("c", 5, 1, "blue")])),
  (8, 9, "Close the method and the class. One single pass over t is all we need, and no extra memory.", None)],
 [(5, "c = a   i: 0 to 1   match", "Let's trace a, b, c against a, h, b, g, d, c. The first letter a matches, so i moves to one.", V([S, T], G, [P("i", 1, 0, "blue"), P("c", 0, 1, "blue")])),
  (5, "c = h   i = 1   no match", "Then h does not match the needed b, so we skip it and i stays at one.", V([S, T], {**G, "1,1": "dim"}, [P("i", 1, 0, "blue"), P("c", 1, 1, "blue")])),
  (5, "c = b   i: 1 to 2   match", "Next b matches, so i becomes two. The g and d that follow do not match c, so i stays.", V([S, T], {**G, "0,1": "green", "1,1": "dim", "1,2": "green", "1,3": "dim", "1,4": "dim"}, [P("i", 2, 0, "blue"), P("c", 4, 1, "blue")])),
  (7, "c = c   i = 3 = length of s   true", "Finally c matches and i becomes three, which equals the length of s, so the answer is true.", V([S, T], {"0,0": "green", "0,1": "green", "0,2": "green", "1,0": "green", "1,1": "dim", "1,2": "green", "1,3": "dim", "1,4": "dim", "1,5": "green"}, [P("i", 2, 0, "blue"), P("c", 5, 1, "blue")]))],
 ("Time is order n, where n is the length of t, since we scan it once. Space is order one, because we keep only the pointer i.", ["Time  O(n)", "Space  O(1)"]))
