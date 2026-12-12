class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        vol = min(heights[l],heights[r])*(r-l)

        while l < r:
            if heights[l] > heights[r]:
                r-=1
            else:
                l+=1
            vol = max(vol, min(heights[l],heights[r])*(r-l))
        return vol