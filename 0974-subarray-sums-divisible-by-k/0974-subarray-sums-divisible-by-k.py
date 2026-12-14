class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        mp = {0:1}
        total = 0
        cnt = 0
        for i in range(len(nums)):
            total += nums[i]
            rem = total % k

            cnt += mp.get(rem,0)
            mp[rem] = mp.get(rem,0)+1
        
        return cnt