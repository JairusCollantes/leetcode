class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """

        m = len(grid)
        n = len(grid[0])

        h = [row[:] for row in grid]
        print(h)
        total = 0

        for r in range(m - 2,-1,-1):
            print(r)
            for c in range(1,n -1):
                print(c)
                if h[r][c] == 1:
                    h[r][c] = 1 + min(
                        h[r + 1][c-1],
                        h[r + 1][c],
                        h[r + 1][c + 1]
                    )
                    total += h[r][c] - 1
        
        h = [row[:] for row in grid[::-1]]
        for r in range(m - 2,-1,-1):
            for c in range(1, n -1):
                if h[r][c] == 1:
                    h[r][c] = 1 + min(
                        h[r + 1][c-1],
                        h[r + 1][c],
                        h[r + 1][c + 1]
                    )
                    total += h[r][c] - 1
        return total
