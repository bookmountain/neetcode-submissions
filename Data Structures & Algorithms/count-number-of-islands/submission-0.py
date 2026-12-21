class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set() # pair (r, c)
        rows = len(grid)
        cols = len(grid[0])
        res = 0

        def dfs(r, c):
            if (
                r < 0 or c < 0 or 
                r >= rows or c >= cols or 
                (r, c) in visited or 
                grid[r][c] == "0"
            ):
                return

            visited.add((r, c))

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visited:
                    res += 1
                    dfs(r, c)

        return res
            
            