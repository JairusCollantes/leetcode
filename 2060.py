class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n , m = len(s1) ,  len(s2)
        memory= {}

        def dfs(i, j, wildcard):
            if i == n and j == m:
                return wildcard == 0
            
            state = (i,j , wildcard)

            if state in memory:
                return memory[state]

            if  i < n and s1[i].isdigit():
                val = 0
                for k in range(i, min(n, i+3)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])

                    if dfs(k + 1, j, wildcard+ val):
                        memory[state] = True
                        return True
                memory[state] = False
                return False
            
            if j < m and s2[j].isdigit():
                val = 0
                for k in range(j, min(m, j+3)):
                    if not s2[k].isdigit():
                        break

                    val = val * 10 + int(s2[k])

                    if dfs(i, k + 1, wildcard - val):
                        memory[state] = True
                        return True
                memory[state] = False
                return False

            if wildcard < 0 and i < n:
                res = dfs(i+1,j ,wildcard + 1)
                memory[state] = res
                return res
            
            if wildcard > 0 and j < m:
                res = dfs(i,j + 1 ,wildcard - 1)
                memory[state] = res
                return res
            
            if wildcard == 0 and i < n and j < m and s1[i] == s2[j]:
                res = dfs(i+1,j + 1 , 0)
                memory[state] = res
                return res
            
            memory[state] = False
            return False

        return dfs(0, 0, 0)
