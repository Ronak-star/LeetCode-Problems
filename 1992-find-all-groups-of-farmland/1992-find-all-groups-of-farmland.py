from typing import List


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        M, N = len(land), len(land[0])
        visited = [[False] * N for _ in range(M)]
        ans = []
        dirs = [(-1, 0), (0, -1), (0, 1), (1, 0)]

        def dfs(x, y, coords):
            visited[x][y] = True
            coords[0] = max(coords[0], x)
            coords[1] = max(coords[1], y)
            for dx, dy in dirs:
                nx, ny = x + dx, y + dy
                if (
                    0 <= nx < M
                    and 0 <= ny < N
                    and land[nx][ny] == 1
                    and not visited[nx][ny]
                ):
                    dfs(nx, ny, coords)

        for r in range(M):
            for c in range(N):
                if land[r][c] == 1 and not visited[r][c]:
                    coords = [r, c]
                    dfs(r, c, coords)
                    ans.append([r, c, coords[0], coords[1]])

        return ans
