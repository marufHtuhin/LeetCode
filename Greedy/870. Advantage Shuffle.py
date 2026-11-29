class Solution(object):
    def advantageCount(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        nums1.sort()
        nums2=sorted([(j,i) for i,j in enumerate(nums2)])
        n,res=len(nums1),[None]*len(nums1)
        i,j=0,n-1
        for k in nums1:
            if k>nums2[i][0]:
                l=nums2[i][1]
                i+=1
            else:
                l=nums2[j][1]
                j-=1
            res[l]=k

        return res