def max_profit(prices):
    # one pass: track the lowest price so far; each day, ask "what if I sold today?"
    best = 0
    low = prices[0]
    for p in prices[1:]:
        best = max(best, p - low)
        low = min(low, p)
    return best


assert max_profit([7, 1, 5, 3, 6, 4]) == 5  # buy at 1, sell at 6
assert max_profit([7, 6, 4, 3, 1]) == 0  # prices only fall
print("31 python ok")
