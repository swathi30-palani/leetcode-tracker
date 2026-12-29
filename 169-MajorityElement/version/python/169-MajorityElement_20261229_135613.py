# Last updated: 12/29/2026, 1:56:13 PM
1class Solution(object):
2    def majorityElement(self, nums):
3        majarity = None
4        count = 0
5
6        for num in nums:
7            if count == 0:
8                majarity = num
9            if num == majarity:
10                count += 1
11            else:
12                count -= 1
13
14        return majarity
15
16        
17        