class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        max_ending = nums[0]
        min_ending = nums[0]
        ans = abs(nums[0])

        for i in range(1,len(nums)):
            prev_max = max_ending
            prev_min = min_ending
            
            max_ending = max(nums[i], prev_max + nums[i])
            min_ending = min(nums[i], prev_min + nums[i])
            
            ans = max(ans, abs(max_ending), abs(min_ending))

        return ans
            