class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        st = []
        ans = [0] * len(temperatures)
        for i in range(len(temperatures) - 1,-1,-1):
            while st and st[-1][0] <= temperatures[i]:
                st.pop()
            
            if not st:
                ans[i] = 0
            else:
                ans[i] = st[-1][1] - i

            st.append((temperatures[i],i))
        
        return ans