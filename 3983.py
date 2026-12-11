class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        a = len(s)
        b = len(t)

        if a > b:
            return False
        
        x = [b] * a
        j = 0 
        
        for i in range(a):
            while j < b and t[j] != s[i]:
                j+= 1
            if j < b:
                x[i] = j
                j+= 1
            else:
                break
        
        if x[a - 1] < b:
            return True
        
        y = [-1] * a
        j = b-1

        for i in range(a -1,-1,-1):
            while j >= 0 and t[j] != s[i]:
                j-= 1
            if j >= 0:
                y[i] = j
                j-= 1
            else:
                break

        for i in range(a):
            if i > 0:
                temp1 = x[i-1]
            else:
                temp1 = -1
            if i < a-1:
                temp2 = y[i + 1]
            else:
                temp2 = b
            if temp1 < b and temp2 >=0 and temp1 + 1 < temp2:
                return True
            
        return False
            
