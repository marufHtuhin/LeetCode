class Solution(object):
    def nextBeautifulNumber(self, n):
        """
        :type n: int
        :rtype: int
        """
        x=n+1
        while True:
            s=str(x)
            balanced=True
            for ch in s:
                d=int(ch)
                if(d==0 or s.count(ch)!=d):
                    balanced=False
                    break
            if balanced:
                return x
            x=x+1