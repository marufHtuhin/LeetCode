class Solution(object):
    def numsSameConsecDiff(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[int]
        """
        res=[1,2,3,4,5,6,7,8,9]
        while n>1:
            temp=[]
            for i in res:
                j=i%10
                if j+k<10:
                    temp.append(i*10+j+k)
                if k!=0 and j-k>=0:
                    temp.append(i*10+j-k)
            res=temp
            n-=1

        return res