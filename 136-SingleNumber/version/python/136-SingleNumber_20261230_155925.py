# Last updated: 12/30/2026, 3:59:25 PM
1class Solution(object):
2    def singleNumber(self, nums):
3        result = 0
4
5        for num in nums:
6            result = result ^ num
7
8        return result
9        
10        