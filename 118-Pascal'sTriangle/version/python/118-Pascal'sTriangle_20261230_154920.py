# Last updated: 12/30/2026, 3:49:20 PM
1class Solution:
2    def generate(self, numRows):
3        pascal = []
4
5        for i in range(numRows):
6            row = [1] * (i + 1) 
7            for j in range(1, i):
8                row[j] = pascal[i - 1][j - 1] + pascal[i - 1][j]
9            pascal.append(row)
10        return pascal