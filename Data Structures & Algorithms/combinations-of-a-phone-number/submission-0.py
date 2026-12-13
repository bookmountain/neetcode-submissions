class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        m = {
            2: "abc",
            3: "def",
            4: "ghi",
            5: "jkl",
            6: "mno",
            7: "pqrs",
            8: "tuv",
            9: "wxyz"
        }
        res = []
        word = ""
        def dfs(i):
            nonlocal word
            if i == len(digits):
                res.append(word)
                return []

            d = digits[i]
            options = m[int(d)]
            
            for o in options:
                word += o
                dfs(i + 1)
                word = word[:-1]

            return res

        return dfs(0)
        
                