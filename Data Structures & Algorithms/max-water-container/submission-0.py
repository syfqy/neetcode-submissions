class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        w = r-l
        max_hl, max_hr = heights[l], heights[r]
        max_area = min(heights[l],heights[r])*w

        while l < r:
            if heights[l] > max_hl:
                w = r-l
                max_area = max(max_area, min(heights[l],max_hr)*w)
            l+=1

        while l < r:
            if heights[r] > max_hr:
                w = r-l
                max_area = max(max_area, min(max_hl, heights[r])*w)

        return max_area