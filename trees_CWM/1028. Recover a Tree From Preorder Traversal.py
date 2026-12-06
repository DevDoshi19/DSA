# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def recoverFromPreorder(self, traversal: str) -> TreeNode | None:
        n = len(traversal)
        nodes = []
        i = 0 
        while i < n :
            depth = 0 
            while i < n and traversal[i] == "-":
                depth += 1
                i+=1 
            
            value = 0 
            while i < n and traversal[i].isdigit() :
                value = value * 10 + int(traversal[i])
                i += 1

            nodes.append((depth,value))
        
        stack = []

        for depth, value in nodes:
            node = TreeNode(value)

            while len(stack) > depth:
                stack.pop()

            if stack:
                parent = stack[-1]

                if parent.left is None:
                    parent.left = node
                else:
                    parent.right = node

            stack.append(node)

        return stack[0]