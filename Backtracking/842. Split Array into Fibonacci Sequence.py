class Solution(object):
    def splitIntoFibonacci(self, num):
        """
        :type num: str
        :rtype: List[int]
        """
        n=len(num)
        res=[]
        def backtrack(index):
            if index==n:
                return len(res)>=3
            curr=0
            for i in range(index,n):
                if i>index and num[index]=='0':
                    break
                curr=curr*10+int(num[i])
                if curr>2**31-1:
                    break
                if len(res)>=2:
                    target=res[-1]+res[-2]
                    if curr<target:
                        continue
                    if curr>target:
                        break
                res.append(curr)
                if backtrack(i+1):
                    return True
                res.pop()
            return False

        backtrack(0)
        return res