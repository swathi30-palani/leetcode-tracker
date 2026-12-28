# Last updated: 12/28/2026, 2:45:17 PM
1class Solution(object):
2    def arraySign(self, nums):
3        h = 0
4
5        for num in nums:
6            if num == 0:
7                return 0
8
9            if num < 0:
10                h = h + 1
11            
12        if h % 2 == 0:
13            return 1
14        return -1
15
16        