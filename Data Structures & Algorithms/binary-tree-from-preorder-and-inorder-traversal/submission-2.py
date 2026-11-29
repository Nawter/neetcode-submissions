# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # build a hashmap mapping index each value in inorder to its index
        indxs = {val: indx for indx, val in enumerate(inorder)}
        # maintain a global preorder index starting at 0.
        self.pre_idx = 0
        # define a recursive function for the inorder range (l,r)
        def dfs(l,r):
        ## inside the function if l>r return None
            if l>r:
                return None
        ## get the root value from preorder at current index, increment the index
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1
        ## lookup the root's position in the hashmap and call it mid
            root = TreeNode(root_val)
            mid = indxs[root_val]
        ## recursively build left  tree with dfs(l, mid-1)
            root.left = dfs(l, mid-1)
        ## recursively build right tree with dfs(mid+1, r)
            root.right = dfs(mid+1,r)
        ## return root node
            return root
        # call dfs function dfs(0, len(inorder)-1)
        return dfs(0, len(inorder)-1)
        