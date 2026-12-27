class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])
        toPacific = set()
        toAtlantic = set()

        def dfs(r, c, pr, pc, origin, visited):
            if origin in toPacific and origin in toAtlantic:
                return
            
            if r < 0 or c < 0:
                toPacific.add(origin)
                return
            if r >= rows or c >= cols:
                toAtlantic.add(origin)
                return
            
            if heights[r][c] > heights[pr][pc] or (r, c) in visited:
                return

            visited.add((r, c))
            dfs(r + 1, c, r, c, origin, visited)
            dfs(r - 1, c, r, c, origin, visited)
            dfs(r, c + 1, r, c, origin, visited)
            dfs(r, c - 1, r, c, origin, visited)

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, r, c, (r, c), set())


        return list(toPacific & toAtlantic)

            
        