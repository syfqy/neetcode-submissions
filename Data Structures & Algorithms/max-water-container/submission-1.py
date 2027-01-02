class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        w = r-l
        max_l, max_r = l, r
        max_hl, max_hr = heights[max_l], heights[max_r]
        max_area = min(heights[l],heights[r])*w

        while l < r:
            if heights[l] > max_hl:
                print(f"new left bar at {l}: {heights[l]} > {max_hl}")
                max_l = l
                max_hl = heights[max_l]
                w = max_r-l
                max_area = max(max_area, min(heights[l],max_hr)*w)
            l+=1

        l, r = 0, len(heights)-1
        while l < r:
            if heights[r] > max_hr:
                print(f"new right bar at {r}: {heights[r]} > {max_hr}")
                max_r = r
                max_hr = heights[max_r]
                w = r-max_l
                max_area = max(max_area, min(max_hl, heights[r])*w)
            r-=1

        return max_area