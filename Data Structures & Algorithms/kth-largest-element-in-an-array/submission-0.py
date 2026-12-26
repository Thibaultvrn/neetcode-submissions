class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        result = sorted(nums)
        return result[-k]