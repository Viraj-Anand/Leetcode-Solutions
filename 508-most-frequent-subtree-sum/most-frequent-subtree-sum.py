from collections import Counter
from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findFrequentTreeSum(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        # Iterative postorder: a node's sum is known once both children's are.
        sums = {}
        freq = Counter()
        stack = [(root, False)]
        while stack:
            node, done = stack.pop()
            if node is None:
                continue
            if not done:
                stack.append((node, True))
                stack.append((node.right, False))
                stack.append((node.left, False))
            else:
                s = node.val
                if node.left is not None:
                    s += sums[node.left]
                if node.right is not None:
                    s += sums[node.right]
                sums[node] = s
                freq[s] += 1
        top = max(freq.values())
        return [s for s, c in freq.items() if c == top]
