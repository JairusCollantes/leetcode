class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """

        n = len(words)

        con = ""
        for i in range(n):
            con += words[i]
            if con == s:
                break
        return con == s
        
            
        
