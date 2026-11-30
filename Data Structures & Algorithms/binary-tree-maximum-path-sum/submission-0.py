# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # maintain a global result res, initialized with root's value
        res = [root.val]
        # define function dfs(node)
        def dfs(node):
            # if node is None return 0
            if not node:
                return 0
            # recursively compute leftmax and rightmax
            left_max = dfs(node.left)
            right_max = dfs(node.right)
            # ignore negative downward paths
            left_max = max(left_max, 0)
            right_max = max(right_max, 0)
            # update global result with the best path through node
            res[0] = max(res[0], node.val+ left_max+ right_max)
            # return the best extensable doward path
            return node.val + max(left_max, right_max)

        dfs(root)
        return res[0]
        