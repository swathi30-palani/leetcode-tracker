# Last updated: 12/28/2026, 4:07:35 PM
1class Solution(object):
2    def rotate(self, nums, k):
3        k = k % len(nums)
4        nums[:] = nums[-k:] + nums[:-k]