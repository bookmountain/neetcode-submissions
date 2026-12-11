class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        perms = []
        used = [False] * len(nums)

        def dfs():
            if len(perms) == len(nums):
                res.append(perms.copy())
                return
                
            for i in range(len(nums)):
                if used[i]:
                    continue
                used[i] = True
                perms.append(nums[i])
                dfs()
                perms.pop()
                used[i] = False

        dfs()
        return res