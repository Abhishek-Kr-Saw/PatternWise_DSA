class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        st = []
        for i in range(len(nums) - 1,-1,-1):
            st.append(nums[i])

        ans = [-1] * len(nums)
        for i in range(len(nums) - 1,-1,-1):
            while st and st[-1] <= nums[i]:
                st.pop()
            
            if st:
                ans[i] = st[-1]

            st.append(nums[i])
        
        return ans