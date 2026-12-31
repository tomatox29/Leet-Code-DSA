class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        common = set(edges[0]).intersection(*edges[1:])
        if edges[0][0]==edges[1][0] or edges[0][0]==edges[1][1]:
            return edges[0][0]
        return edges[0][1]