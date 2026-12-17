class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        n = len(nums)
        pref = [2] * n
        pref[0] = 1
        suff = [2] * n
        suff[n-1] = 1


        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                pref[i] = pref[i-1] +1
        
        for i in range(n-3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                suff[i] = suff[i + 1] + 1

        ans = max(pref)

        for i in range(n):
            if i > 0:
                ans = max(ans, pref[i - 1] + 1 )
            if i < n-1:
                ans = max(ans, suff[i + 1] + 1 )
            
            if 0 < i <n-1:
                gap = nums[i + 1] - nums[i - 1]
                if gap % 2 == 0:
                    step = gap//2
                    merge = 3

                    if i >=2 and nums[i-1] - nums[i-2] == step:
                        merge += pref[i-1] - 1
                    if i + 2 < n and nums[i+2] - nums[i + 1] == step:
                        merge += suff[i+1] - 1
                    ans =max(ans, merge)
                    

        return ans
