class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        s=len(edges)
        l=[]
        for i in range(s):
            for j in range(2):
                if edges[i][j] not in l:
                    l.append(edges[i][j])
                else:
                    return edges[i][j]
