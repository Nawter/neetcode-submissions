# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSubtree(self, root: Optional[TreeNode], subtree: Optional[TreeNode]) -> bool:
#         STEP 0: What should an empty node (None) return?
#         → this fills the  if not node:  line
# QUESTION 1: Is it a Binary Search Tree?
#             (every left value is smaller, every right value is bigger)
#    YES → Do:       use the rule to choose a side. Smaller → go left. Bigger → go right.
#          Problems: validate BST, lowest common ancestor, kth smallest
#    NO  → go to Question 2
# QUESTION 2: Does each node need an answer FROM its children?
#    YES → Do:       fill in the  return combine(...)  line
#          Problems: max depth, same tree, subtree, invert, max path sum
#    NO  → go to Question 3
# QUESTION 3: Does each node need information FROM its parent?
#    YES → Do:       fill in the  from_parent  parameter
#          Problems: level order, build tree, validate BST
#    NO  → go to Question 4
# QUESTION 4: Are you turning a tree into a list, or a list into a tree?
#    YES → Do:       handle the node BEFORE calling left and right
#          Problems: serialize / deserialize, build tree
        if not subtree:
            return True
        if not root:
            return False
        if self.isSame(root, subtree):
            return True
        
        return self.isSubtree(root.left, subtree) or self.isSubtree(root.right, subtree)


    def isSame(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        elif p and q:
            if p.val != q.val:
                return False
        else:
            return False
        
        return self.isSame(p.left, q.left) and self.isSame(p.right, q.right)

        
        












