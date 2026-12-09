class NumArray:

    def __init__(self, nums: list[int]):
        self.arr = []
        total = 0

        for i in range(0,len(nums)):
            total += nums[i]
            self.arr.append(total)

    def sumRange(self, left: int, right: int) -> int:
        if left == 0: return self.arr[right]
        return self.arr[right] - self.arr[left-1]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)