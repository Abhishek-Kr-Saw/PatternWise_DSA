class Solution:
    def simplifyPath(self, path: str) -> str:
        st = [] # take stack
        parts = path.split("/") # split on the basis of '/'
        # "/.../a/../b/c/../d/./: -> ['', '...', 'a', '..', 'b', 'c', '..', 'd', '.', '']

        for char in parts:
            if char == '.' or char == "":
                continue  # we can skip for empty or '.'

            elif char == "..":
                # means we have to go one step back
                # only when stack have some character
                if st:
                    st.pop()

            else:
                st.append(char) # apart from this just push it into the stack
        
        if not st: # means an empty stack
            return "/" 

        return "/" + "/".join(st)  # separator.join(list)