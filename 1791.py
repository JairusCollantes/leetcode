class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        freq = {}
        for edge in edges:
            freq[edge[0]] =  freq.get(edge[0], 0) + 1
            freq[edge[1]] =  freq.get(edge[1], 0) + 1
         
        for node, count in freq.items():
            if count == len(edges):
                return node
        return -1
           
