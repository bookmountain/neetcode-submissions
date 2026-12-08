class WordDictionary:
    class TrieNode:
        def __init__(self):
            self.children = {}
            self.endOfWord = False

    def __init__(self):
        self.root = self.TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = self.TrieNode()
            cur = cur.children[c]
        cur.endOfWord = True

    def search(self, word: str) -> bool:
        i = 0
        def dfs(node):
            nonlocal i
            if i == len(word):
                return node.endOfWord
            c = word[i]
            if c == ".":
                i += 1
                return any(dfs(child) for child in node.children.values())
            if c not in node.children:
                return False
            
            i+= 1
            return dfs(node.children[c])

        return dfs(self.root)
            
            