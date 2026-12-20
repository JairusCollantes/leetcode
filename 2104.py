class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total = 0
        n = len(nums)
        for i in range(n):
            minimum = nums[i]
            maximun = nums[i]
            for j in range(i, n):
                minimum = min(minimum, nums[j])
                maximun = max(maximun, nums[j])
                total += maximun - minimum
        return total

''' Optimal Solution
class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)
        stack = []
        total = 0

        # Sum of subarray maximums
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] < nums[i]):
                j = stack.pop()
                k = stack[-1] if stack else -1
                total += nums[j] * (j - k) * (i - j)

            stack.append(i)

        stack = []

        # Subtract sum of subarray minimums
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] > nums[i]):
                j = stack.pop()
                k = stack[-1] if stack else -1
                total -= nums[j] * (j - k) * (i - j)

            stack.append(i)

        return total
'''
