from collections import Counter
class Solution(object):
    def canReorderDoubled(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        c=Counter(arr)
        for i in sorted(arr,key=abs):
            if c[i]==0:
                continue
            if c[i*2]==0:
                return False
            c[i]-=1
            c[i*2]-=1

        return True