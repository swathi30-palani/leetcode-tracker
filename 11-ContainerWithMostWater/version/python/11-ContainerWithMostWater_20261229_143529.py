# Last updated: 12/29/2026, 2:35:29 PM
1class Solution(object):
2    def maxArea(self, height):
3        left = 0 
4        right = len(height) - 1
5        max_water =0 
6
7        while left < right:
8            
9            water = min(height[left], height[right]) * (right - left)
10
11            max_water = max(max_water,water)
12
13            if height[left] < height[right]:
14                left += 1 
15            else: 
16                right -= 1
17        return max_water
18