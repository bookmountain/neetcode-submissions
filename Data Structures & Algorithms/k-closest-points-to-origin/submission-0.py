class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = []
        
        for x, y in points:
            dist_sq = x**2 + y**2
            min_heap.append((dist_sq, [x, y]))
            
        heapq.heapify(min_heap)
        
        result = []
        for _ in range(k):
            dist_sq, point = heapq.heappop(min_heap)
            result.append(point)
            
        return result