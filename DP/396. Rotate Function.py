class Solution(object):
    def maxRotateFunction(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total,f,n=0,0,len(nums)
        for i in range(n):
            total+=nums[i]
            f+=i*nums[i]
        res=f
        for i in range(1,n):
            f+=total-n*nums[-i]
            res=max(res,f)

        return res