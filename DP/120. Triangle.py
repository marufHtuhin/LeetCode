class Solution(object):
    def minimumTotal(self, triangle):
        """
        :type triangle: List[List[int]]
        :rtype: int
        """
        for i in range(len(triangle)-2,-1,-1):
            for j in range(len(triangle[i])):
                below=triangle[i+1][j]
                right=triangle[i+1][j+1]
                triangle[i][j]+=min(below,right)

        return triangle[0][0]