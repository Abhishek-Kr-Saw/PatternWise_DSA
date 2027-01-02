class Solution:
    def lowerBound(self, arr, x):
        # code here
        low = 0
        high = len(arr) - 1
        ans = high + 1      
        while low <= high:
            mid = low + (high - low) // 2
            if arr[mid] >= x:
                high = mid - 1
                ans = mid
            else:
                low = mid + 1
            
        return ans

    def upperBound(self, arr, x):
        # code here
        low = 0
        high = len(arr) - 1
        ans = high + 1       
        while low <= high:
            mid = low + (high - low) // 2
            if arr[mid] > x:
                high = mid - 1
                ans = mid
            else:
                low = mid + 1
            
        return ans

    def searchRange(self, nums: list[int], target: int) -> list[int]:
        lb = self.lowerBound(nums,target)
        if lb == -1 or nums[lb] != target:
            return [-1,-1]
        return [lb,self.upperBound(nums,target)-1]