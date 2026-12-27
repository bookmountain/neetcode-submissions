class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i: [] for i in range(numCourses)}
        in_degree = [0] * numCourses

        for course, prereq in prerequisites:
            adj[prereq].append(course)
            in_degree[course] += 1

        q = deque(i for i in range(numCourses) if in_degree[i] == 0)
        completed = 0

        while q:
            cur = q.popleft()
            completed += 1

            for next_course in adj[cur]:
                in_degree[next_course] -= 1
                if in_degree[next_course] == 0:
                    q.append(next_course)


        return completed == numCourses
