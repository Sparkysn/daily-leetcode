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


