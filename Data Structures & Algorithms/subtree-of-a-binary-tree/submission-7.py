# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSubtree(self, root: Optional[TreeNode], subtree: Optional[TreeNode]) -> bool:
        if not subtree:
            return True
        if not root:
            return False
        
        if self.isSameTree(root,subtree):
            return True

        return self.isSubtree(root.left, subtree) or self.isSubtree(root.right, subtree)
        
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p and q:
            if p.val != q.val:
                return False
        elif not p and not q:
            return True
        else:
            return False


        return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)
        