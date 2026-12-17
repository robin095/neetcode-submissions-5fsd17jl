class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        target = k * threshold
        count = 0
        L = 0
        total = 0
        for R in range(len(arr)):
            if R < k-1:
                total += arr[R]
                continue
            total += arr[R]
            if total >= target:
                count += 1
            total -= arr[L]
            L += 1
        
        return count
            


