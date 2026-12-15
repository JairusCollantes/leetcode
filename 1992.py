class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        m, n = len(land), len(land[0])

        result = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    r1 , c1 = r , c
                    while r1 + 1 < m and land[r1+1][c1] ==1:
                        r1 += 1
                    while c1 + 1 < n and land[r1][c1 + 1] ==1:
                        c1 += 1 
                    
                    result.append([r,c,r1,c1])

                    for i in range(r,r1+1):
                        for j in range(c,c1+1):
                            land[i][j] = 0

        return result
        
