class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # 2D Solution

        dp = defaultdict(int)

        dp[0] = 1 # (0 elements, 0 sum) -> 1 way
                     # 1 way to sum to 0 with first 0 elements

        for i in range(len(nums)):
            next_dp = defaultdict(int)
            for cur_sum, count in dp.items():
                next_dp[cur_sum + nums[i]] += count
                next_dp[cur_sum - nums[i]] += count
            dp = next_dp

        return dp[target]

        # # Memoization & Recursion
        # dp = {} # (index, cur_sum)

        # # n *sum(nums) (O(n * m))
        # # Bottom Up
        # def backtrack(i, cur_sum):
        #     if (i, cur_sum) in dp:
        #         return dp[(i, cur_sum)]

        #     if i == len(nums):
        #         return 1 if cur_sum == target else 0

        #     return 
        #     (backtrack(i + 1, cur_sum + nums[i]) + backtrack(i + 1, cur_sum - nums[i]))
            
        # return backtrack(0, 0)