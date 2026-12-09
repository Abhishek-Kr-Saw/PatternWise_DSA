class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        max_ending = nums[0]
        min_ending = nums[0]
        maxsum,minsum = nums[0],nums[0]
        total = nums[0]

        for i in range(1, len(nums)):
            max_ending = max(nums[i], max_ending + nums[i])
            min_ending = min(nums[i], min_ending + nums[i])

            maxsum = max(maxsum, max_ending)
            minsum = min(minsum, min_ending)
            total += nums[i]

        if maxsum < 0:
            return maxsum

        return max(maxsum, total - minsum)
