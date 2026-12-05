class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        
        for braket in s:

            if braket in ["[", "{", "("]:
                stack.append(braket)
            
            elif braket in ["]", "}", ")"]:
                if not stack:
                    return False
                
                top = stack[-1]

                if braket == ')' and top != '(':
                    return False
                elif braket == ']' and top != '[':
                    return False
                elif braket == '}' and top != '{':
                    return False

                stack.pop()

        return not stack