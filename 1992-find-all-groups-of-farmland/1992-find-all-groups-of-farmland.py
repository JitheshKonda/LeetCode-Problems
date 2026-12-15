
class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        ans = []

        for r in range(m):
            for c in range(n):

                if land[r][c] == 1:

                    bottom = r
                    right = c

                    # Find bottom boundary
                    while bottom + 1 < m and land[bottom + 1][c] == 1:
                        bottom += 1

                    # Find right boundary
                    while right + 1 < n and land[r][right + 1] == 1:
                        right += 1

                    ans.append([r, c, bottom, right])

                    # Mark the entire rectangle as visited
                    for i in range(r, bottom + 1):
                        for j in range(c, right + 1):
                            land[i][j] = 0

        return ans
