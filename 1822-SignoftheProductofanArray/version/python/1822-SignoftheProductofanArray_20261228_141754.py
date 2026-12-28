# Last updated: 12/28/2026, 2:17:54 PM
1class Solution(object):
2    def arraySign(self, nums):
3        sigh = 0
4
5        for num in nums:
6            if num == 0:
7                return 0
8
9            if num < 0:
10                sigh = sigh + 1
11
12        if sigh % 2 == 0:
13            return 1
14        return -1
15
16        