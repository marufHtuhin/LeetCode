class Solution(object):
    def maxUniqueSplit(self, s):
        """
        :type s: str
        :rtype: int
        """
        def split(s,d=set()):
            if s:
                res=0
                for i in range(len(s)):
                    t=s[:i+1]
                    if t not in d:
                        d.add(t)
                        res=max(res,split(s[i+1:]))
                        d.remove(t)

                return res
            return len(d)

        return split(s)