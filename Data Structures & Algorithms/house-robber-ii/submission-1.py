class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def helper(nums):
            memo = {}

            def dfs(i):
                if i < 0:
                    return 0

                if i in memo:
                    return memo[i]

                memo[i] = max(nums[i] + dfs(i - 2), dfs(i - 1))
                
                return memo[i]

            return dfs(len(nums) - 1)

        return max(helper(nums[1:]), helper(nums[:-1]))