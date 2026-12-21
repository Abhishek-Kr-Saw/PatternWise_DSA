class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        for ch in s:
            if len(st) == 0: st.append(ch)
            elif ch == ')' and st[-1] == '(': st.pop()
            elif ch == '}' and st[-1] == '{': st.pop()
            elif ch == ']' and st[-1] == '[': st.pop()
            else: st.append(ch)
        return len(st) == 0
             