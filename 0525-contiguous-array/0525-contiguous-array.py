class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        mp = {0:-1} #currentSum:index
        currSum = 0
        ans,maxLen = 0,0
        for i in range(len(nums)):
            if nums[i] == 0:
                currSum -= 1 
            else: currSum += 1
        
            if currSum in mp: 
                maxLen = i - mp.get(currSum,0)
                ans = max(ans,maxLen)
            else:
                mp[currSum] = mp.get(currSum,0)+i

        return ans
             