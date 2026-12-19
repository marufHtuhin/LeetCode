import itertools
class Solution(object):
    def isAdditiveNumber(self, num):
        """
        :type num: str
        :rtype: bool
        """
        n=len(num)
        for i,j in itertools.combinations(range(1, n),2):
            a,b=num[:i],num[i:j]
            if (len(a)>1 and a[0]=='0') or \
               (len(b)>1 and b[0]=='0'):
                continue
            while j < n:
                c=str(int(a)+int(b))
                if not num.startswith(c, j):
                    break
                j+= len(c)
                a,b=b,c
            if j==n:
                return True
                
        return False