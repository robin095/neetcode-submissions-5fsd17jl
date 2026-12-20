class Solution:
    def maxTurbulenceSize(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return 1
        elif len(nums) == 2:
            if nums[0] != nums[1]:
                return 2
            else: return 1
        
        L, max_length = 0, 0
        for R in range(2, len(nums)):
            if ((nums[R] - nums[R-1] > 0) and (nums[R-1] - nums[R-2] < 0)) or ((nums[R] - nums[R-1] < 0) and (nums[R-1] - nums[R-2] > 0)):
                max_length = max(max_length, R-L+1)
                continue
            else:
                L = R - 1
                if nums[R] == nums[L]:
                    max_length = max(1, max_length)
                else:
                    max_length = max(max_length, R-L+1)
        
        return max_length