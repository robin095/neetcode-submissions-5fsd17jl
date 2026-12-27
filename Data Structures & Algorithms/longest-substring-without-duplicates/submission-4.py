class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)
        L = 0
        count, maxCount = 1, 1
        seen = set(s[L])
        for R in range(1, len(s)):
            if s[R] not in seen:
                count += 1
                maxCount = max(maxCount, count)
                seen.add(s[R])
            else:
                while s[R] in seen:
                    seen.remove(s[L])
                    L += 1
                seen.add(s[R])
                count = R - L + 1
        return maxCount
        