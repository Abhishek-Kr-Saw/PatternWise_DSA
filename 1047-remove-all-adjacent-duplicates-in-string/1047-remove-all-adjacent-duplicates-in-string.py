class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for ch in s:
            if not stack: stack.append(ch)
            else: 
                if stack[-1] == ch:
                    stack.pop()
                else:
                    stack.append(ch)

        ans = []
        while stack:
            ans.append(stack[-1])
            stack.pop()

        ans =  "".join(ans)
        ans = ans[::-1]
        return ans