class Solution:
    def longestPalindrome(self, s: str) -> str:
        start = 0
        maxLen = 0

        for i in range(len(s)):
            for l, r in [(i, i), (i, i + 1)]:
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    if r - l + 1 > maxLen:
                        start = l
                        maxLen = r - l + 1

                    l -= 1

                    r += 1

        return s[start: start + maxLen]