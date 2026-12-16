class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        if len(nums)==0:
            return [[]]
        else:
            p=self.permute(nums[1:])
            res=[]
            for i in p:
                for j in range(len(i)+1):
                    k=i[:]
                    k.insert(j,nums[0])
                    res.append(k)

        return res