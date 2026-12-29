class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pref = [0] * n
        for u, v in edges:
            pref[v] |= 1 << u
        nodes = []
        for i in range(n):
            nodes.append((1 << i, pref[i], score[i]))
        f= [-1] * (1 << n)
        f[0] = 0
        for s, profit in enumerate(f):
            if profit == -1:
                continue
            pos = s.bit_count()+ 1
            for bit, need, value in nodes:
                if s & bit or s & need != need:
                    continue
                t = s | bit
                candidate = profit + pos * value
                if candidate > f[t]:
                    f[t]= candidate
        return f[-1]
            
