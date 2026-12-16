class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        for coord in points:
            x, y = coord
            d = math.sqrt(x**2 + y**2)
            distances.append((d, [x, y]))

        heapq.heapify(distances)

        res = []
        for _ in range(k):
            d, coord = heapq.heappop(distances)
            res.append(coord)

        return res