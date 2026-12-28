"""

169. Majority Element
Attempted
Easy

Topics
conpanies icon
Companies
Given an array nums of size n, return the majority element.

The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.

 

Example 1:

Input: nums = [3,2,3]
Output: 3
Example 2:

Input: nums = [2,2,1,1,1,2,2]
Output: 2
 

Constraints:

n == nums.length
1 <= n <= 5 * 104
-109 <= nums[i] <= 109
The input is generated such that a majority element will exist in the array.
 

Follow-up: Could you solve the problem in linear time and in O(1) space?
"""

# time: O(n^2)
# space: O(1)
# brute force

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        majority = (len(nums) // 2) + 1
        for num in nums:
            count = 0
            for x in nums:
                if num == x:
                    count += 1
                    if count >= majority:
                        return num
        return -1

# time: O(n)
# space: O(n)
# hashmap

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        majority = (len(nums) // 2) + 1
        hashmap = {}
        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1
            if hashmap[num] >= majority:
                return num
        return -1

# time: O(nlogn)
# spacec: O(n)
# sorting

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        nums.sort()
        return nums[len(nums)//2]

# time: O(n)
# space: O(1)
# bit manipulation

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        half = len(nums) // 2
        answer = 0

        for position in range(32):
            ones = 0
            for num in nums:
                bit = (num >> position) & 1    # keep most right bit 00..001 & shifted bits
                if bit == 1:
                    ones += 1
            if ones > half:
                if position == 31:  # last bit is negative number
                    answer -= 2**31
                else:
                    answer += 2**position
        return answer

# time: O(n)
# space: O(1)
# randomization

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        half = len(nums) // 2

        while True:
            count = 0
            candidate = random.choice(nums)
            for x in nums:
                if x == candidate:
                    count += 1
            
            if count > half:
                return candidate

# time: O(n)
# space: O(1)
# DP, survival theory

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = 0
        candidate = None
        for num in nums:
            if count == 0:
                candidate = num
            if num == candidate:
                count += 1
            else:
                count -= 1
        return candidate

# time: O(nlogn) , logn levels, n merges
# space: O(logn), recusion stack only one path from top of tree is active
# divide and conquer

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        def solve(lo, hi):
            if lo == hi:
                return nums[lo]
            mid = lo + (hi - lo) // 2
            left = solve(lo,mid)
            right = solve(mid+1,hi)

            if left == right:
                return left
            
            left_count = 0
            right_count = 0
            for i in range(lo, hi + 1):
                if nums[i] == left:
                    left_count += 1
                elif nums[i] == right:
                    right_count += 1
            if left_count > right_count:
                return left
            return right
        return solve(0,len(nums)-1)
