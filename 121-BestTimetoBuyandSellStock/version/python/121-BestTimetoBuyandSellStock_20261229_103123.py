# Last updated: 12/29/2026, 10:31:23 AM
1class Solution(object):
2    def maxProfit(self, ps):
3        min_p = ps[0]
4        max_p = 0
5
6        for p in ps:
7            if p < min_p:
8                min_p = p
9
10            profit = p - min_p
11
12            max_p = max(max_p,profit)
13        return max_p
14
15
16
17        
18        