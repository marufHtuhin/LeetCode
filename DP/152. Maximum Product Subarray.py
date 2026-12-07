class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        maxi=float('-inf')
        pref=suff=1
        for i in range(n):
            pref*=nums[i]
            suff*=nums[n-i-1]
            maxi=max(maxi,pref,suff)
            if pref==0:
                pref=1
            if suff==0:
                suff=1

        return maxi