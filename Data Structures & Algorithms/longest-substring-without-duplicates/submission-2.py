class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L, count, maxCount = 0, 0, 0
        seen = {}

        for R in range(len(s)):
            if s[R] not in seen:
                seen[s[R]] = R
                count += 1
                if count >= maxCount:
                    maxCount = count
                continue
            else:
                temp = seen[s[R]]
                while L < temp + 1:
                    del seen[s[L]]
                    L += 1
                L = temp + 1
                count = R - L + 1
                seen[s[R]] = R
        return maxCount


        