class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        max_seen, max_length = 0, 0
        seen = defaultdict(int)
        for R in range(len(s)):
            seen[s[R]] += 1
            max_seen = max(seen[s[R]], max_seen)
            if (((R-L+1) - max_seen) <= k):
                max_length = max(max_length, R-L+1)
                continue
            else: 
                if seen[s[L]] == max_seen: max_seen -= 1
                seen[s[L]] -= 1
                L +=1
        return max_length
