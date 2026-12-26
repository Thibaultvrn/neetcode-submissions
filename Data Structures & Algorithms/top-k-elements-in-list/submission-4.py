class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counted = {}

        for num in nums:
            if num in counted:
                counted[num] +=1
            else:
                counted[num] = 1

        result = sorted(counted, key=counted.get, reverse=True)

        return result[:k]

        