class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        low, high = 0,0
        ans = float('-inf')
        countZero = 0
        while high < len(nums):
            if nums[high] == 0: countZero += 1
            while countZero > k:
                if nums[low] == 0: countZero -= 1
                low += 1
            window_len = high - low + 1
            ans = max(ans, window_len)
            high += 1
        return ans
