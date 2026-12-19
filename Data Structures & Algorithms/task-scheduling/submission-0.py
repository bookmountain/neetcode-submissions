class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = {}
        for t in tasks:
            count[t] = 1 + count.get(t, 0)
        
        max_heap = [-c for c in count.values()]
        heapq.heapify(max_heap)
        
        # ["A","A","A","B","C"] => [-3, -1, -1]
        cycles = 0
        queue = deque() # (-cnt, cycles + n)
        
        while max_heap or queue:
            cycles += 1
            # -3, -1, -1
            if max_heap:
                cnt = 1 + heapq.heappop(max_heap)
                if cnt < 0:
                    queue.append((cnt, cycles + n)) # (-2, 1 + 2)

            if queue and queue[0][1] == cycles:
                heapq.heappush(max_heap, queue.popleft()[0])

        return cycles
                


