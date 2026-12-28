class Solution(object):
    def countMaxOrSubsets(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        dp=[0]*(1<<17)
        dp[0]=1
        maxi=0
        for i in nums:
            for j in range(maxi,-1,-1):
                dp[j|i]+=dp[j]
            maxi|=i

        return dp[maxi]