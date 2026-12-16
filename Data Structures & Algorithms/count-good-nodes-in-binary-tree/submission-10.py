# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0

        def dfs(Node, highest):
            if not Node:
                return None
            
            if Node.val >= highest:
                highest = Node.val
                self.count += 1
            
            dfs(Node.left, highest)
            dfs(Node.right, highest)
        
        dfs(root, -float('inf'))

        return self.count