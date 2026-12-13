# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # STEP 0: What should an empty node (None) return?
        # → this fills the  if not node:  line
        # QUESTION 1: Is it a Binary Search Tree?
        #             (every left value is smaller, every right value is bigger)
        #    YES → Do:       use the rule to choose a side. Smaller → go left. Bigger → go right.
        #          Problems: validate BST, lowest common ancestor, kth smallest
        #    NO  → go to Question 2
        # QUESTION 2: Does each node need an answer FROM its children?
        #    YES → Do:       fill in the  return combine(...)  line
        #          Problems: max depth, same tree, subtree, invert, max path sum
        #    NO  → go to Question 3
        # QUESTION 4: Are you turning a tree into a list, or a list into a tree?
        # YES → Do:       handle the node BEFORE calling left and right
        # Problems: serialize / deserialize, build tree
        if not p and not q:
            return True
        elif p and q:
            if p.val != q.val:
                return False
        else:
            return False

        return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)
        