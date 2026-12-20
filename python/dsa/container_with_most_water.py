class Solution:
    def maxArea(self, height: list[int]) -> int:
        fullarea = 0
        n = len(height)
        i = 0
        j = n - 1

        while i < j:
            ##first get the hight
            minHeight = min(height[i], height[j])
            ### so we got the heigh then get the width
            area = minHeight * (i - j)
            fullarea = max(area, fullarea)
            if height[i] < height[j]:
                i += 1
            else:
                j -= 1
        return fullarea
