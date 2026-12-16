# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=, NoDefault0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        out = []
        
        def dfs(Node, depth):
            if not Node:
                return None
            
            if len(out) == depth:
                out.append(Node.val)
            
            dfs(Node.right, depth + 1)
            dfs(Node.left, depth + 1)
        
        dfs(root, 0)

        return out