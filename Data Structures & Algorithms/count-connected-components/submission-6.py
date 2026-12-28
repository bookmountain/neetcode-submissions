class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # [0, 1, 2, 3, 4]
        parent = list(range(n))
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
                parent[root_b] = root_a
                res -= 1

        return res