class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        i = 0
        j = 0
        count = 0
        ans = set()

        for j in range(n):
            if s[j] in ans:
                ans.remove(s[i])
                i += 1
                count = max(count, j - i + 1)
        return count
