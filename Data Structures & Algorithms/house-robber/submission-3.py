class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1: return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])
        t1 = nums[0]
        t2 = nums[1]

        for i in range(2, len(nums)):
            t1, t2 = max(t1, t2), t1 + nums[i]
        
        return max(t1, t2)