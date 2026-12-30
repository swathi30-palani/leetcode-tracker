# Last updated: 12/30/2026, 9:14:04 AM
1class Solution(object):
2    def twoSum(self, nums, target):
3        for i in range(len(nums)):
4            for j in range(i + 1, len(nums)):
5
6                if nums[i] + nums[j] == target:
7                    return [ i , j ]
8        