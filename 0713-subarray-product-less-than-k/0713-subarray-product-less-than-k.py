class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        low,high,count = 0,0,0
        product = 1
        while high < len(nums):
            product *= nums[high]
            while low <= high and product >= k:
                product /= nums[low]
                low += 1
            if product < k:
                count += high - low + 1
            
            high += 1
            
        return count