class Solution:
    def climbStairs(self, n: int) -> int:
        cache = [0, 1] + [None] * n
        def fib_c(n):
            if cache[n] is None:
                cache[n] = fib_c(n - 1) + fib_c(n - 2)
            return cache[n]

        return fib_c(n + 1)