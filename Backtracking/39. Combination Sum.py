class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        dp=[[] for _ in range(target+1)]
        dp[0]=[[]]
        for i in candidates:
            for j in range(i,target+1):
                for k in dp[j-i]:
                    dp[j].append(k+[i])

        return dp[target]