class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {i: [] for i in range(n)}

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()
        res = 0
        for i in range(n):
            if i in visited:
                continue

            q = deque()
            q.append(i)
            visited.add(i)
            res += 1
            while q:
                cur = q.popleft()
                for neighbor in adj[cur]:
                    if neighbor not in visited:
                        q.append(neighbor)
                        visited.add(neighbor)

        return res