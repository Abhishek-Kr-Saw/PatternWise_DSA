class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        mp = {')': '(', '}': '{', ']': '['}
        for ch in s:
            if ch in mp:
                if not st or st[-1] != mp[ch]: return False
                st.pop()

            else:
                st.append(ch)

        return not st