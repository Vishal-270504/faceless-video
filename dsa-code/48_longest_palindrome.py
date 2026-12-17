def longest_palindrome(s):
    best = ""

    def expand(l, r):
        # walk outward while both ends match; the palindrome is what is left inside
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1
            r += 1
        return s[l + 1:r]

    for i in range(len(s)):
        for piece in (expand(i, i), expand(i, i + 1)):  # odd length, then even length
            if len(piece) > len(best):
                best = piece
    return best


assert longest_palindrome("babad") in ("bab", "aba")
assert longest_palindrome("cbbd") == "bb"
assert longest_palindrome("a") == "a"
print("48 python ok")
