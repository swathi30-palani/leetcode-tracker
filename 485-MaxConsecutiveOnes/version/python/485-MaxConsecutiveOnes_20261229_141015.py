# Last updated: 12/29/2026, 2:10:15 PM
1class Solution(object):
2    def findMaxConsecutiveOnes(self, nums):
3        count = 0
4        max_count = 0
5        for num in nums:
6            if num == 1:
7                count += 1
8            else:
9                count = 0
10
11            if count > max_count:
12                max_count = count
13        return max_count
14
15
16        
17        