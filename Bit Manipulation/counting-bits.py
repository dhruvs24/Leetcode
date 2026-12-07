# Brute Force solution
class Solution:
    def countBits(self, n: int) -> List[int]:
        output = []
        output.append(0)
        for i in range(1, n + 1):
            res = 0
            num = i
            while num > 0:
                res += num % 2
                num = num >> 1
            output.append(res)
        return output

# Optimal solution - DP
class Solution:
    def countBits(self, n: int) -> List[int]:
        dp = [0] * (n + 1)
        offset = 1
        for i in range(1, n + 1):
            if offset * 2 == i:
                offset = i
            dp[i] = 1 + dp[i - offset]
        return dp