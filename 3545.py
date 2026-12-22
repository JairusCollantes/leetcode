class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """

        freq = {}
        
        for char in s:
            freq[char] = freq.get(char,0) + 1
        
        n = sorted(freq.values())

        if len(n) <=k:
            return 0
        return sum(n[: len(n) - k ])
