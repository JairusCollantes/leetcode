class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        n = len(s)
        s = list(s)
        for i in range(1,n,2):
            s[i] = chr(ord(s[i-1])+int(s[i]))
        
        return "".join(s)
