from collections import defaultdict
class Solution(object):
    def findSubstringInWraproundString(self, s):
        """
        :type s: str
        :rtype: int
        """
        c=defaultdict(int)
        maxi=0
        for i in range(len(s)):
            if i>0 and (ord(s[i])-ord(s[i-1]))%26==1:
                maxi+=1
            else:
                maxi=1
            c[s[i]]=max(c[s[i]],maxi)

        return sum(c.values())