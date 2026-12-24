class Solution(object):
    def circularPermutation(self, n, start):
        """
        :type n: int
        :type start: int
        :rtype: List[int]
        """
        res=[0]
        for i in range(n):
            res.extend([(1<<i) | j for j in res[::-1]])
        i=res.index(start)

        return res[i:]+res[:i]