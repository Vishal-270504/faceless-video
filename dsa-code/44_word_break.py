def word_break(s, words):
    # ok[i] is True when the first i characters can be split into dictionary words
    ok = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        for w in words:
            if i >= len(w) and ok[i - len(w)] and s[i - len(w):i] == w:
                ok[i] = True
                break
    return ok[-1]


assert word_break("leetcode", ["leet", "code"]) is True
assert word_break("applepenapple", ["apple", "pen"]) is True
assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
print("44 python ok")
