class Solution:
    def isValid(self, s: str) -> bool:
        CloseToOpen = {
            "]":"[",
            "}":"{",
            ")": "("
        }
        
        stack = []

        for char in s:
            if char in CloseToOpen:
                if stack and stack[-1] == CloseToOpen[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        
        return True if not stack else False