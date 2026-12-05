def coin_change(coins, amount):
    INF = amount + 1  # more coins than any real answer, so it means "not reachable"
    dp = [0] + [INF] * amount  # dp[a] = fewest coins that make a
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] <= amount else -1

assert coin_change([1, 2, 5], 11) == 3
assert coin_change([2], 3) == -1
assert coin_change([1], 0) == 0
assert coin_change([186, 419, 83, 408], 6249) == 20
print("16 python ok")
