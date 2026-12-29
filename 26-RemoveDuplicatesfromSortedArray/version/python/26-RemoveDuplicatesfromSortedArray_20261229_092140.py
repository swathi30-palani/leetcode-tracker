# Last updated: 12/29/2026, 9:21:40 AM
1class Solution(object):
2    def removeDuplicates(self, nums):
3        i = 0
4        for j in range(1, len(nums)):
5            if nums[i] != nums[j]:
6                i += 1
7                nums[i] = nums[j]
8        return i + 1
9