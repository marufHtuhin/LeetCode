class Solution(object):
    def findTargetSumWays(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        total=sum(nums)
        if abs(target)>total or (target+total)%2!=0:
            return 0
        n=(target+total)//2
        dp=[0]*(n+1)
        dp[0]=1
        for i in nums:
            for j in range(n,i-1,-1):
                dp[j]+=dp[j-i]

        return dp[n]