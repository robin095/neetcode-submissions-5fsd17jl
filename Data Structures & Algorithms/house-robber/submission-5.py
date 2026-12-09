class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1: return nums[0]
        t1, t2 = 0, 0
        for i in range(len(nums)):
            if i == 0:
                t1 = nums[i]
            elif i == 1:
                t2 = max(t1, nums[1])
            else: 
                temp = t2
                t2 = max(nums[i] + t1, t2)
                t1 = temp   

        return t2              
        