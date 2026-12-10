class Solution(object):
    def coinChange(self, coins, amount):
        """
        :type coins: List[int]
        :type amount: int
        :rtype: int
        """
        dp={}
        def solve(amount):
            if amount==0:
                return 0
            if amount<0:
                return float('inf')
            if amount in dp:
                return dp[amount]
            c=float('inf')
            for i in coins:
                res=solve(amount-i)
                c=min(c,1+res)

            dp[amount]=c
            return c

        ans=solve(amount)
        return ans if ans!=float('inf') else -1
