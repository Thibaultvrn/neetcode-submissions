class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        CharSet = set()
        l = 0
        maxi = 0

        for r in range(len(s)):
            while s[r] in CharSet:
                CharSet.remove(s[l])
                l+=1

            CharSet.add(s[r])
            maxi = max(maxi, r-l +1)
        return maxi