import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import *

Pr = [7, 1, 5, 3, 6, 4]
ep(63, 122, "Best Time to Buy and Sell Stock II", "Greedy", "Q63StockII.java",
 [("LeetCode one twenty-two, Best Time to Buy and Sell Stock Two. Given daily prices, you may buy and sell many times. Find the maximum profit.", V([Pr], None, None, None, True), C("LeetCode 122", "Stock II", "Price on each day.", "Buy and sell many times.")),
  ("Take seven, one, five, three, six, four. Buy at one, sell at five, profit four. Buy at three, sell at six, profit three. The total is seven.", V([Pr], {"1": "green", "2": "coral", "3": "green", "4": "coral"}, None, None, True), C("Example", "[7, 1, 5, 3, 6, 4]", "4 + 3  =  7")),
  ("Today's topic is the greedy method. Whenever the price rises from one day to the next, just collect that gain. Let's write it in Java.", V([Pr], None, [P("i", 1, 0, "blue")], None, True), C("Today's topic", "Greedy", "Price goes up?", "Collect the gain."))],
 [(1, 2, "Class Solution, and a method that takes the daily prices and returns the best total profit.", None),
  (3, None, "profit holds our running total, and it starts at zero, because we have earned nothing yet.", V([Pr], None, None, ("profit", [0]), True)),
  (4, None, "Loop with i from index one, so that every day can be compared with the day just before it.", V([Pr], {"1": "blue", "0": "dim"}, [P("i", 1, 0, "blue")], ("profit", [0]), True)),
  (5, None, "If today's price is higher than yesterday's price, there is a gain we could have taken.", V([Pr], {"2": "coral", "1": "blue"}, [P("i", 2, 0, "blue")], ("profit", [0]), True)),
  (6, None, "Add that difference to profit. We only need the climbs, not when we buy.", V([Pr], {"1": "green", "2": "green"}, [P("i", 2, 0, "blue")], ("profit", [4]), True)),
  (7, 8, "The two braces close the if and the loop. Days where the price falls or stays flat add nothing.", None),
  (9, None, "Return profit, which is the total of every single climb in the price chart.", V([Pr], {"1": "green", "2": "green", "3": "green", "4": "green"}, None, ("profit", [7]), True)),
  (10, 11, "Close the method and the class. The whole solution is one pass, with no extra storage.", None)],
 [(5, "i = 1   7 to 1   drop", "Trace seven, one, five, three, six, four. At index one the price falls from seven to one, so we add nothing.", V([Pr], {"0": "dim", "1": "blue"}, [P("i", 1, 0, "blue")], ("profit", [0]), True)),
  (6, "i = 2   1 to 5   +4", "At index two the price climbs from one to five. We collect four, so profit becomes four.", V([Pr], {"1": "green", "2": "green"}, [P("i", 2, 0, "blue")], ("profit", [4]), True)),
  (6, "i = 4   3 to 6   +3", "The price drops to three, which adds nothing. Then it climbs to six, so we add three.", V([Pr], {"1": "green", "2": "green", "3": "green", "4": "green"}, [P("i", 4, 0, "blue")], ("profit", [7]), True)),
  (9, "i = 5   6 to 4   profit = 7", "The last day falls from six to four, so nothing is added. We return profit, which is seven.", V([Pr], {"1": "green", "2": "green", "3": "green", "4": "green", "5": "dim"}, [P("i", 5, 0, "blue")], ("profit", [7]), True))],
 ("Time is order n, because we make one pass over the prices. Space is order one, because we keep a single number.", ["Time  O(n)", "Space  O(1)"]))
