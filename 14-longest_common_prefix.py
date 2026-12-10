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

# time: O(S), S = total char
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

# time: O(S), best O(n*minLen), S = total char, n = total number of string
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

# time: O(S*logm) , S = total chars, m is length of shortest string
# space: O(1)
# binary search

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        lo = 0
        hi = float("inf")
        for s in strs:
            hi = min(hi, len(s))
        
        def is_common(n):
            p = strs[0][:n]
            for s in strs:
                if not s.startswith(p):
                    return False
            return True
        
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            if is_common(mid):
                lo = mid + 1
            else:
                hi = mid - 1
        return strs[0][:hi]
        
