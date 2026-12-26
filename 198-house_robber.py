"""

198. House Robber
Solved
Medium

Topics
conpanies icon
Companies
You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed, the only constraint stopping you from robbing each of them is that adjacent houses have security systems connected and it will automatically contact the police if two adjacent houses were broken into on the same night.

Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.

 

Example 1:

Input: nums = [1,2,3,1]
Output: 4
Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3).
Total amount you can rob = 1 + 3 = 4.
Example 2:

Input: nums = [2,7,9,3,1]
Output: 12
Explanation: Rob house 1 (money = 2), rob house 3 (money = 9) and rob house 5 (money = 1).
Total amount you can rob = 2 + 9 + 1 = 12.
 

Constraints:

1 <= nums.length <= 100
0 <= nums[i] <= 400
"""

# time: O(n)
# space: O(n)
# top-down DP (memoization)

class Solution:
    def rob(self, nums: list[int]) -> int:
        memo = {}
        def dfs(i):
            if i >= len(nums):
                return 0
            if i in memo:
                return memo[i]
            memo[i] = max(dfs(i+1), nums[i] + dfs(i+2))
            return memo[i]
        return dfs(0)

# time: O(n)
# space: O(1)
# bottom-up DP (tabulation)

class Solution:
    def rob(self, nums: list[int]) -> int:
        nxt, nxt2 = 0, 0
        for x in reversed(nums):
            nxt, nxt2 = max(x+nxt2, nxt), nxt
        return nxta
     


