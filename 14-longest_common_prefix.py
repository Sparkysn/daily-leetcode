"""

14. Longest Common Prefix
Solved
Easy

Topics
conpanies icon
Companies
Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string "".

 

Example 1:

Input: strs = ["flower","flow","flight"]
Output: "fl"
Example 2:

Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.
 

Constraints:

1 <= strs.length <= 200
0 <= strs[i].length <= 200
strs[i] consists of only lowercase English letters if it is non-empty.
"""

# time: O(n)
# space: O(1)
# horizontal scanning

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        prefix = strs[0]
        for s in strs:
            while not s.startswith(prefix):
                prefix = prefix[:-1]
                if prefix == "":
                    return ""
        return prefix

# time: O(n)
# space: O(1)
# vertical scanning

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        for i, c in enumerate(strs[0]):
            for s in strs[1:]:
                if i == len(s) or s[i] != c:
                    return strs[0][:i]
        return strs[0]

# time: O(S), S = total chars
# space: O(mlogn) , m = length of a string, n = number of string
# divide and conquer

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        def lcp(l,r):
            if l == r:
                return strs[l]
            mid = l + (r - l) // 2
            return common(lcp(l,mid),lcp(mid+1,r))
        def common(a,b):
            i = 0
            while i < min(len(a),len(b)) and a[i] == b[i]:
                i += 1
            return a[:i]
        return lcp(0,len(strs)-1)
