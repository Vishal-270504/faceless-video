import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

# ---- 75 Reverse Vowels of a String
W = ["h", "e", "l", "l", "o"]
L = "stack"
ep(75, 345, "Reverse Vowels of a String", "Stack", "Q75ReverseVowels.java",
 [("LeetCode three forty-five, Reverse Vowels of a String. Reverse only the vowels of a string, and leave every other letter exactly in place. Vowels are a e i o u.", V([W]), C("LeetCode 345", "Reverse Vowels", "Reverse only the vowels.", "Other letters stay.")),
  ("Take hello. Its vowels are e and o. Swap their places, and we get holle, while the h and the two l letters stay exactly where they were.", V([W], {"1": "coral", "4": "coral"}), C("Example", "hello  ->  holle")),
  ("Today's topic is a stack. Push every vowel, then walk the string again and pop them back out in reverse. Let's write it in Java.", V([W], None, None, (L, ["-"])), C("Today's topic", "Stack", "Last in, first out.", "Pops vowels reversed."))],
 [(1, 2, "Class Solution, with a method that takes the string s and returns the new string.", V([W])),
  (3, None, "v holds all ten vowels, lower and upper case, so one lookup tests a letter.", V([W], {"1": "blue", "4": "blue"})),
  (4, None, "st is a stack of characters. Pushing and popping at the top means the last pushed comes out first.", V([W], None, None, (L, ["-"]))),
  (5, None, "Copy the string into a character array c, since arrays can be changed.", V([W])),
  (6, 7, "First pass. For each letter x in c, if v contains it, it is a vowel, so push it onto the stack.", V([W], {"1": "green", "4": "green"}, None, (L, ["e", "o"]))),
  (8, 9, "Second pass, over each index i. If the letter at i is a vowel, then this is a spot to refill.", V([W], {"1": "blue"}, [P("i", 1, 0, "blue")], (L, ["e", "o"]))),
  (10, None, "Overwrite it with the vowel popped from the stack. The latest vowel goes to the first spot, so the order flips.", V(["h o l l o".split()], {"1": "green"}, [P("i", 1, 0, "blue")], (L, ["e"]))),
  (11, 13, "Build a new string from c and return it. The last braces close the method and the class.", V([["h", "o", "l", "l", "e"]], {"1": "green", "4": "green"}))],
 [(7, "stack = e, o", "Trace hello. The first pass pushes vowels e then o, so o is on top of the stack.", V([W], {"1": "green", "4": "green"}, None, (L, ["e", "o"]))),
  (10, "i = 1   pop o", "Second pass. At index one is the vowel e. We pop o, and write it there.", V([["h", "o", "l", "l", "o"]], {"1": "coral"}, [P("i", 1, 0, "blue")], (L, ["e"]))),
  (10, "i = 4   pop e", "At index four is the vowel o. The stack gives e, so e goes to the end.", V([["h", "o", "l", "l", "e"]], {"4": "coral", "1": "green"}, [P("i", 4, 0, "blue")], (L, ["-"]))),
  (11, "result = holle", "The h and the two l letters never moved. The result is holle.", V([["h", "o", "l", "l", "e"]], {"0": "green", "1": "green", "2": "green", "3": "green", "4": "green"}))],
 ("Time is order n, two passes over the string. Space is order n, for the stack and the character array.", ["Time  O(n)", "Space  O(n)"]))
