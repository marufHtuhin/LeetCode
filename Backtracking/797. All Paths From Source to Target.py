class Solution(object):
    def allPathsSourceTarget(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: List[List[int]]
        """
        d={}
        if not graph:
            return []
        for i in range(len(graph)):
            d[i]=graph[i]
        n=len(graph)
        stack=[(0,[0])]
        res=[]
        while stack:
            node,path=stack.pop()
            if node==n-1:
                res.append(path)
            for i in d[node]:
                stack.append((i,path+[i]))
        return res