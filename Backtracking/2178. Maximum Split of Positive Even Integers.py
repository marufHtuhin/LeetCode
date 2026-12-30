class Solution(object):
    def maximumEvenSplit(self, finalSum):
        """
        :type finalSum: int
        :rtype: List[int]
        """
        s=set()
        if finalSum%2!=0:
            return s
        else:
            i=0
            j=2
            while i<finalSum:
                i+=j
                s.add(j)
                j+=2
            if i==finalSum:
                return s
            else:
                s.discard(i-finalSum)
                return s