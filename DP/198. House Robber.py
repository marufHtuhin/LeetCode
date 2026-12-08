class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        i,j=0,0
        for k in nums:
            i,j=j,max(j,i+k)

        return j