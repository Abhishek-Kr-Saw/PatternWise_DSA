class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        lsum,endSum = nums[0],nums[0]
        for i in range(1,len(nums)):
            # we have 2 choices -> either merge or become independent
            choice1 = endSum + nums[i]
            choice2 = nums[i]
            endSum = max(choice1,choice2)
            lsum = max(endSum,lsum)
        return lsum             