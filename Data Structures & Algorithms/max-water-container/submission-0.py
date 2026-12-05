class Solution:
    def maxArea(self, heights: List[int]) -> int:

        area_max = 0
        left = 0
        right = len(heights)-1


        while left < right:

            cur_area = min(heights[left], heights[right]) * (right - left)
            area_max = max(area_max, cur_area)

            if heights[left] >= heights[right]:
                right -= 1
            else:
                left += 1

        return area_max


        