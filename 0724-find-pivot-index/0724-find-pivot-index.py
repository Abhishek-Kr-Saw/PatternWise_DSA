class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        # prefix = {}
        # suffix = {}
        # lsum, rsum = 0,0
        # for i in range(0,len(nums)):
        #     lsum += nums[i]
        #     rsum += nums[len(nums) - i - 1]

        #     prefix[i] = lsum
        #     suffix[len(nums) - i - 1] = rsum

        # for i in range(0,len(prefix)):
        #     if prefix[i] == suffix[i]:
        #         return i

        # return -1
        
        # totalsum = leftsum + currentElement + rightsum
        totalsum = sum(nums)
        lsum = 0

        for i in range(len(nums)):
            rsum = totalsum - nums[i] - lsum
            if lsum == rsum:
                return i
            lsum += nums[i]
        return -1
        