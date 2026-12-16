# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def dfs(Node, lowest, highest):

            if not Node:
                return True

            if not (lowest < Node.val < highest):
                return False
            
            left = dfs(Node.left, lowest, Node.val)
            right = dfs(Node.right, Node.val, highest)

            return left and right
        
        return dfs(root, float('-inf'), float('inf'))