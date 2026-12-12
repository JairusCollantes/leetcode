class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        print(nums[-1])
        maxs = max(nums[-1] * nums[-2] * 100000 , nums[-1] * nums[-2] * -100000 , nums[-1] * nums[0] * 100000 , nums[0] * nums[-1] * -100000,
        nums[1] * nums[0] * 100000 , nums[0] * nums[1] * -100000)
        print(maxs)
        return maxs
        
