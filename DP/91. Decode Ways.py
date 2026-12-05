class Solution(object):
    def numDecodings(self, s):
        """
        :type s: str
        :rtype: int
        """
        if s is None or s[0]=='0':
            return 0
        dp=[1]*len(s)
        for i in range(1,len(s)): 
            dp[i]=0 if int(s[i])==0 else dp[i-1]
            if 10<=int(s[i-1:i+1])<=26:
                dp[i]+=dp[i-2 if i>1 else 0]   
                
        return dp[-1]