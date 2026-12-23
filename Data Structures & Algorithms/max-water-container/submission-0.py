class Solution:
    def maxArea(self, nums: List[int]) -> int:
        L, R = 0, len(nums) - 1
        max_area = 0
        
        while L < R:
            area = min(nums[L], nums[R]) * (R - L)
            max_area = max(max_area, area)
            if nums[L] < nums[R]:
                L += 1
            elif nums[L] >= nums[R]:
                R -= 1
        return max_area
            
        