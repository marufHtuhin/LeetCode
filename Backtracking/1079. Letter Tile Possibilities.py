from itertools import permutations
class Solution(object):
    def numTilePossibilities(self, tiles):
        """
        :type tiles: str
        :rtype: int
        """
        s=set()
        tiles=list(tiles)
        for i in range(1,len(tiles)+1):
            x=permutations(tiles,i)
            for j in x:
                s.add(j)

        return len(s)