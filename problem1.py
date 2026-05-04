def max_sum_substring(s):
    n = len(s)
    s = s * 2

    seen = {}
    left = 0
    total = 0
    res = 0

    for right in range(len(s)):
        ch = s[right]
        val = ord(ch) - 96

        if ch in seen and seen[ch] >= left:
            while left <= seen[ch]:
                total -= (ord(s[left]) - 96)
                left += 1

        seen[ch] = right
        total += val

        if total > res:
            res = total

    return res


print(max_sum_substring("abca"))
