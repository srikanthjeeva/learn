class Solution:
    def isValid(self, s: str) -> bool:
        braces = {"]": "[", "}": "{", ")": "("}
        stack=[]
        for item in s:
            if item in braces:
                if stack and stack[-1] == braces[item]:
                    stack.pop()
                else:
                    return False 
            else:
               stack.append(item)
        
        return not stack

        