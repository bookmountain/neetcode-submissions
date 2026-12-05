# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        res = 0
        def inorder(node, k):
            nonlocal count
            nonlocal res
            if not node: return True
            if not inorder(node.left, k): return False
            count += 1
            if count == k:
                res = node.val
                return False
            return inorder(node.right, k)
            
        inorder(root, k)
        return res