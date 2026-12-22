import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

Raw = ["A", "b", ",", "B", "a"]
Cl = ["a", "b", "b", "a"]
ep(64, 125, "Valid Palindrome", "Two pointers", "Q64ValidPalindrome.java",
 [("LeetCode one twenty-five, Valid Palindrome. Given a sentence, ignore case, spaces and punctuation. Return true if it reads the same forward and backward.", V([Raw]), C("LeetCode 125", "Valid Palindrome", "Ignore case and symbols.", "Same forward and back?")),
  ("Take A man, a plan, a canal, Panama. With only letters, it reads the same in both directions, so the answer is true.", V([Raw], {"2": "dim"}), C("Example", "A man, a plan, a canal: Panama", "->  true", "race a car  ->  false")),
  ("Today's topic is two pointers. One starts at the left end, one at the right end, and they walk toward each other. Let's write it in Java.", V([Cl], None, [P("l", 0, 0, "blue"), P("r", 3, 0, "coral")]), C("Today's topic", "Two pointers", "l starts at the left.", "r starts at the right."))],
 [(1, 2, "Class Solution, and a method that takes the string s and returns true or false.", None),
  (3, None, "First lowercase everything, then delete every character that is not a letter or a digit. Now only real characters remain.", V([Cl], {"0": "green", "1": "green", "2": "green", "3": "green"})),
  (4, None, "l is the left pointer at the first character, and r is the right pointer at the last one.", V([Cl], None, [P("l", 0, 0, "blue"), P("r", 3, 0, "coral")])),
  (5, None, "Keep going while l is still left of r. When they meet, every pair has been checked.", V([Cl], {"0": "blue", "3": "coral"}, [P("l", 0, 0, "blue"), P("r", 3, 0, "coral")])),
  (6, None, "Compare the character at l with the one at r, then step l right and r left.", V([Cl], {"0": "green", "3": "green"}, [P("l", 1, 0, "blue"), P("r", 2, 0, "coral")])),
  (7, 8, "If the two characters differ, it cannot be a palindrome, so we return false right away. The brace closes the loop.", None),
  (9, None, "If the loop finishes with no mismatch, every pair matched, so return true.", V([Cl], {"0": "green", "1": "green", "2": "green", "3": "green"})),
  (10, 11, "Close the method and the class. Two pointers walking inward, in one single pass.", None)],
 [(4, "l = 0   r = 3", "Cleaned, the string is a, b, b, a. The pointers start at the two ends, index zero and index three.", V([Cl], None, [P("l", 0, 0, "blue"), P("r", 3, 0, "coral")])),
  (6, "a = a   l = 1   r = 2", "The first a and the last a match, since we lowercased everything. Both pointers move one step toward the middle.", V([Cl], {"0": "green", "3": "green"}, [P("l", 1, 0, "blue"), P("r", 2, 0, "coral")])),
  (6, "b = b   l = 2   r = 1", "Next, b matches b. Now l has moved past r, the pointers cross, and the loop ends.", V([Cl], {"0": "green", "1": "green", "2": "green", "3": "green"}, [P("l", 2, 0, "blue"), P("r", 1, 0, "coral")])),
  (9, "no mismatch   true", "No pair ever differed, so every character had its mirror partner, and we return true.", V([Cl], {"0": "green", "1": "green", "2": "green", "3": "green"}))],
 ("Time is order n, one cleanup and one pass. Space is order n, because the cleaned copy of the string takes room.", ["Time  O(n)", "Space  O(n)"]))
