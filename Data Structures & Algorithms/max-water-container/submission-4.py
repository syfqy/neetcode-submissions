class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        max_area = 0
        max_hl, max_hr = l, r

        while l < r:
            w = r-l
            area = min(heights[l],heights[r])*w
            max_area = max(max_area, area)
            max_hl, max_hr = max(max_hl, heights[l]), max(max_hr, heights[r])
            if max_hl < max_hr:
                l+=1
            else:
                r-=1

        return max_area