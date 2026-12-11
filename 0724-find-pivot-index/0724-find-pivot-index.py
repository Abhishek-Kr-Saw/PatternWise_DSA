class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        prefix = {}
        suffix = {}
        lsum, rsum = 0,0
        for i in range(0,len(nums)):
            lsum += nums[i]
            rsum += nums[len(nums) - i - 1]

            prefix[i] = lsum
            suffix[len(nums) - i - 1] = rsum

        for i in range(0,len(prefix)):
            if prefix[i] == suffix[i]:
                return i

        return -1
        