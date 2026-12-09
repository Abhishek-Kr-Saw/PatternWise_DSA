class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        arr = list()
        sum = 0
        for i in range(0,len(nums)):
            sum += nums[i]
            arr.append(sum)
        return arr