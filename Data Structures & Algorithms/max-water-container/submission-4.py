class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l, r = 0, len(heights) -1
        res = (r-l) * min(heights[l], heights[r])
        while l < r:
            
            if heights[r] >= heights[l]:
                l += 1
                curr_area = (r-l) * min(heights[l], heights[r])
                res = max(curr_area, res)
                
            else:
                r -=1
                curr_area = (r-l) * min(heights[l], heights[r])
                res = max(curr_area, res)
                
        return res
