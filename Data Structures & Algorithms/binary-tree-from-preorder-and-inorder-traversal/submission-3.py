# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # preorder = [1,2,3,4], inorder = [2,1,3,4]
        
        # if not preorder or not inorder: return None
        # root = TreeNode(preorder[0])
        # mid = inorder.index(preorder[0])
        
        # root.left = self.buildTree(preorder[1:mid + 1], inorder[:mid])
        # root.right = self.buildTree(preorder[mid + 1:], inorder[mid + 1:])

        # return root

        index = {value: i for i, value in enumerate(inorder)}
        i = 0
        def build(l, r):
            nonlocal i
            if l > r:
                return None
            root_value = preorder[i]
            root = TreeNode(root_value)
            i += 1
            mid = index[root_value]
            root.left = build(l, mid - 1)
            root.right = build(mid + 1, r)
            
            return root

        return build(0, len(inorder) - 1)
            
