class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # only add open parathesis if open < n
        # only add a closing paranthesis if closed < open
        # valid IIF open == closed == n
        
        path = ""
        res = []
        def dfs(opened, closed):
            nonlocal path
            if opened == closed == n:
                res.append(path)
                return

            if opened < n:
                path += "("
                dfs(opened + 1, closed)
                path = path[:-1]

            if closed < opened:
                path += ")"
                dfs(opened, closed + 1)
                path = path[:-1]

        dfs(0, 0)

        return res