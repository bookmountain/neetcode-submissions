class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # [0, 1, 2, 3, 4]
        parent = list(range(n))
        rank = [1] * n
        res = n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]

            return x
        # edges = [[0,1],[1,2],[3,4]]
        for a, b in edges:
            root_a, root_b = find(a), find(b)
            if root_a != root_b:
                if rank[root_a] < rank[root_b]:
                    root_a, root_b = root_b, root_a
                parent[root_b] = root_a
                rank[root_a] += rank[root_b]
                res -= 1

        return res