class Solution:
    def isValid(self, s: str) -> bool:
        # stack: left fill
        stack=[]
        # dict: right check
        match={
            ")":"(",
            "}":"{",
            "]":"["
        }

        for char in s:
            #right -check
            if char in match:
                if not stack:
                    return False
                if stack.pop()!= match[char]:
                    return False
    
            # stack: left fill
            else:
                stack.append(char)
        
        return not stack
 