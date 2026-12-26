class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = {}
        for i in bulbs:
            freq[i] = freq.get(i, 0) + 1 
        return sorted([i for i, freq in freq.items() if freq % 2 != 0])
        
