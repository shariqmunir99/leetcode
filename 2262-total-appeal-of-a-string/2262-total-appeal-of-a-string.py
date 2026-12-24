class Solution:
    def appealSum(self, s: str) -> int:
        dp = [0] * len(s)
        dp[0] = 1

        seen = {s[0]: 0}
        repeated = 0
        for i in range(1, len(s), 1):
            if seen.get(s[i]) is not None:
                repeated = repeated + i + 1 -  abs(seen.get(s[i]) - i)
            
            seen[s[i]] = i
            dp[i] = dp[i - 1] + (((i + 1)*(i + 2)) // 2) - repeated

        return dp[len(s) - 1]

             