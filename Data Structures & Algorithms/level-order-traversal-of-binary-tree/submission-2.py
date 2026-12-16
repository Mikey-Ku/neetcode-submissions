# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        order = []
    
        def DFS(Node, depth):
            if not Node:
                return None
            if len(order) == depth:
                order.append([])
            order[depth].append(Node.val)
            DFS(Node.left, depth + 1)
            DFS(Node.right, depth + 1)
        
        DFS(root, 0)

        return order




