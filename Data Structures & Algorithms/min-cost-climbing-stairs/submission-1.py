class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # step 0 and step 1 cost 0 as you can start at either
        prev2, prev1 = 0, 0

        # top is beyond the last index so + 1
        for i in range(2, len(cost) + 1):
            cur = min(prev1 + cost[i - 1], prev2 + cost[i - 2])
            prev2 = prev1
            prev1 = cur

        return prev1

