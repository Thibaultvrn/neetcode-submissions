class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        t = []
        for char in s:
            if char.isalnum():
                t.append(char)
        return (t == t[::-1])