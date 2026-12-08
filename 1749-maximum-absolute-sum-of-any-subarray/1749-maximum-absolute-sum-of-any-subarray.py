class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        max_ending = nums[0]
        min_ending = nums[0]
        ans = nums[0]

        if len(nums) == 1: return abs(ans)

        for i in range(1,len(nums)):
            prev_max = max_ending
            prev_min = min_ending

            choice1 = nums[i]
            choice2 = prev_max + nums[i]
            choice3 = prev_min + nums[i]
            
            max_ending = max(choice1, choice2)
            min_ending = min(choice1, choice3)
            
            ans = max(abs(ans), max(abs(max_ending),abs(min_ending)))
        return ans
            