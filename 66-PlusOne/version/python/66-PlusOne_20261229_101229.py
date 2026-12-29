# Last updated: 12/29/2026, 10:12:29 AM
1class Solution(object):
2    def plusOne(self, digits):
3        for i in range(len(digits) -1 , -1 , -1):
4            digits[i] += 1
5            if digits[i] < 10:
6                return digits
7            digits[i] = 0
8        return[1] + digits