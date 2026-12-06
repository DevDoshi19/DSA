# Definition for a binary tree node.
from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        prev = None
        mini = float("inf")

        def dfs(node):
            nonlocal prev, mini
            if not node :
                return 0 
            
            dfs(node.left)

            if prev is not None:
                mini = min(mini,abs(prev-node.val))

            prev = node.val 
            dfs(node.right)

        dfs(root)
        return mini
    
    # Time complexity: O(n)
    # Space complexity: O(h) where h is the height of the tree

    # simple inorder traversal and keep track of the previous node value and calculate the minimum difference between the current node value and the previous node value.