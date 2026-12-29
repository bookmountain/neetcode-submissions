# beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]
#             dot --- dog
#            / |       | \
# hit --- hot  |       |  cog
#            \ |       | /
#             lot --- log

# word ladder is a graph, and shortest path so we use BFS for this

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        words = set(wordList)     
        if endWord not in words:
            return 0
            
        q = deque()
        q.append(beginWord)
        visited = set()
        visited.add(beginWord)
        count = 1

        while q:
            for _ in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return count
                for i in range(len(word)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        neighbor = word[:i] + c + word[i + 1:]
                        if neighbor in words and neighbor not in visited:
                            q.append(neighbor)
                            visited.add(neighbor)
            count += 1
        return 0
