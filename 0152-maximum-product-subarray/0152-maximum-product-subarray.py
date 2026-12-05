class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        maxEnding = nums[0]
        minEnding = nums[0]
        ans = nums[0]
        for i in range(1,len(nums)):
            # we have 3 choices -> 1.either be independent, 2.or become max among independent or merge, 3.or minimum among independent or merge
            v1 = nums[i]
            v2 = maxEnding*nums[i]
            v3 = minEnding*nums[i]

            maxEnding = max(v1, max(v2,v3))
            minEnding = min(v1, min(v2,v3))

            ans = max(ans,maxEnding)

        return ans