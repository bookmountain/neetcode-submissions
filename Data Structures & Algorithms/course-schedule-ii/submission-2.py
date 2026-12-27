class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = {i: [] for i in range(numCourses)}
        in_degree = [0] * numCourses
        
        for course, prereq in prerequisites:
            adj[prereq].append(course)
            in_degree[course] += 1

        q = deque()
        res = []
        for i in range(numCourses):
            if in_degree[i] == 0:
                q.append(i)
                res.append(i)

        while q:
            cur = q.popleft()

            for next_course in adj[cur]:
                in_degree[next_course] -= 1
                if in_degree[next_course] == 0:
                    q.append(next_course)
                    res.append(next_course)

        return res if len(res) == numCourses else []
