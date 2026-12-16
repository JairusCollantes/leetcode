class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        
        pref = [1] * n
        suff = [1] * n

        for i in range(1,n):
            if nums[i] >= nums[i -1]:
                pref[i] = pref[i - 1] + 1
        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1
        ans = max(pref)
        for i in range(n):
            if i > 0:
                a = pref[i-1]
            else:
                a = 0
            if i + 1 < n:
                b = suff[i+1]
            else:
                b = 0
            if 0 < i < n-1 and nums[i-1] > nums[i+1]:
                ans = max(ans, a + 1, b + 1)
            else:
                ans = max(ans, a + b + 1)
        return ans
