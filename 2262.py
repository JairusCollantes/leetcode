class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        total = 0
        freq = {}
        for i , char in enumerate(s):
            prev = freq.get(char,-1)
            total += (i - prev) * (n - i)
            freq[char] = i

        return total
