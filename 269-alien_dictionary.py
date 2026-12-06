"""

Test Result
269. Alien Dictionary
Solved
Hard

Topics
conpanies icon
Companies
There is a new alien language that uses the English alphabet. However, the order of the letters is unknown to you.

You are given a list of strings words from the alien language's dictionary. Now it is claimed that the strings in words are sorted lexicographically by the rules of this new language.

If this claim is incorrect, and the given arrangement of string in words cannot correspond to any order of letters, return "".

Otherwise, return a string of the unique letters in the new alien language sorted in lexicographically increasing order by the new language's rules. If there are multiple solutions, return any of them.

 

Example 1:

Input: words = ["wrt","wrf","er","ett","rftt"]
Output: "wertf"
Example 2:

Input: words = ["z","x"]
Output: "zx"
Example 3:

Input: words = ["z","x","z"]
Output: ""
Explanation: The order is invalid, so return "".
 

Constraints:

1 <= words.length <= 100
1 <= words[i].length <= 100
words[i] consists of only lowercase English letters.
"""

# time: O(C)
# time: O(1)
# kahn (BFS)

class Solution:
    def alienOrder(self, words: list[str]) -> str:
        # step 1: create data structure
        adj = defaultdict(set)
        in_degree = {}
        for word in words:
            for c in word:
                in_degree[c] = 0
        # step 2: populate adj and in_degree
        for i in range(len(words)-1):
            first_word = words[i]
            second_word = words[i+1]
            shorter = min(len(first_word),len(second_word))

            found_diff = False
            for j in range(shorter):
                c = first_word[j]
                d = second_word[j]
                if c != d:
                    if d not in adj[c]:
                        adj[c].add(d)
                        in_degree[d] += 1
                    found_diff = True
                    break
            # no diff letter, first word needs to be shorter or equal to second word
            if not found_diff and len(first_word) > len(second_word):
                return ""
        
        # step 3: run the kahn algo, start with in_degree 0
        output = []
        queue = deque()
        for c in in_degree:
            if in_degree[c] == 0:
                queue.append(c)
        while queue:
            c = queue.popleft()
            output.append(c)
            for d in adj[c]:
                in_degree[d] -= 1
                if in_degree[d] == 0:
                    queue.append(d)
        
        # if all letters not in output, cycle exist
        if len(output) < len(in_degree):
            return ""
        return "".join(output)

# time: O(C)
# space: O(1)
# DFS

class Solution:
    def alienOrder(self, words: list[str]) -> str:
        # step 1: create data structure
        reverse_adj = {}

        for word in words:
            for c in word:
                reverse_adj[c] = []
        # step 2: populate areverse_adj
        for i in range(len(words)-1):
            first_word = words[i]
            second_word = words[i+1]
            shorter = min(len(first_word),len(second_word))

            found_diff = False
            for j in range(shorter):
                c = first_word[j]
                d = second_word[j]
                if c != d:
                    reverse_adj[d].append(c)
                    found_diff = True
                    break
            # no diff letter, first word needs to be shorter or equal to second word
            if not found_diff and len(first_word) > len(second_word):
                return ""
        
        # step 3: dfs
        # true means finished, false means on-going path, not found means haven't started for letter
        seen = {}
        output = []

        # returns true if no cycle
        def visit(node)->bool:
            if node in seen:
                # if false means cycle
                return seen[node]
            seen[node] = False
            for next_node in reverse_adj[node]:
                if not visit(next_node):
                    return False
            seen[node] = True
            output.append(node)
            return True
        
        for node in reverse_adj:
            if not visit(node):
                return ""
        
        return "".join(output)
        
