class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        CloseToOpen = {"]": "[", ")":"(" , "}": "{"}

        for char in s:
            if char in CloseToOpen:
                if stack and CloseToOpen[char] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        
        return True if not stack else False