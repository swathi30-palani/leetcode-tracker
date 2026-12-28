# Last updated: 12/28/2026, 2:54:29 PM
1class Solution(object):
2    def maxProduct(self, nums):
3        largest = 0
4        second = 0
5
6        for num in nums:
7            if num > largest:
8                second = largest
9                largest = num
10
11            elif num > second:
12                second = num
13
14        return (largest - 1) * (second -1)
15        