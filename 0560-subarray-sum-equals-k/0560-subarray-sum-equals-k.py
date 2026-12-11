class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        mp = {0:1}
        total,cnt = 0,0
        
        for i in range(0,len(nums)):
            total += nums[i]
            val = total - k
            if val in mp:
                cnt += mp[val]
            mp[total] = mp.get(total,0)+1

        return cnt