class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)

        prefNums = [0] * (n + 1)
        prefCost = [0] * (n + 1)

        for i in range(n):
            prefNums[i+1] = prefNums[i] + nums[i]
            prefCost[i+1] = prefCost[i] + cost[i]

        result = [float('inf')] * (n + 1)
        result[n] = 0

        for i in range(n-1,-1,-1):
            for j in range(i, n):
                total = (
                    prefNums[j + 1] * (prefCost[j + 1] - prefCost[i])
                    + k * (prefCost[n] - prefCost[i]) + result[j + 1]
                )
                result[i] = min(result[i], total)
        

        return result[0]
