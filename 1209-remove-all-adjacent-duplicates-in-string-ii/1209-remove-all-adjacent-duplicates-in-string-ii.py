class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        st = []
        
        for ch in s:
            if st and st[-1][0] == ch:
                if st[-1][1] == k-1:
                    st.pop()
                else:
                    st[-1] = (ch, st[-1][1] + 1)
            else:
                st.append((ch, 1))

        ans = []
        while st:
            ch,cnt = st.pop()
            for i in range(cnt):
                ans.append(ch)
        
        
        return "".join(ans[::-1])