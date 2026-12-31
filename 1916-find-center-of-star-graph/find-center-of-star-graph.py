class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        first = (edges[0][0], edges[0][1])
        return edges[1][0] if edges[1][0] in first else edges[1][1]

        
        