class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        a = [1] + nums + [1]
        n = len(a)

        dp = [[0] * n for _ in range(n)]

        for left in range(n - 3, -1, -1):
            for right in range(left + 2, n):
                best = 0
                boundary = a[left] * a[right]

                for k in range(left + 1, right):
                    coins = (
                        dp[left][k]
                        + dp[k][right]
                        + boundary * a[k]
                    )
                    best = max(best, coins)

                dp[left][right] = best

        return dp[0][n - 1]