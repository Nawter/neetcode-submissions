# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        # use dfs preorder
        def dfs(node):  
        # if the node is None append "N"
        # else append the value of the code
                if not node:
                    res.append("N")
                    return

                res.append(str(node.val))
        # Recursively go through the left and right childs
                dfs(node.left)
                dfs(node.right)    
        # join list with comma and return a string
        dfs(root)
        return ",".join(res)
  
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        # split string into vals
        vals = data.split(",")
        # use index to process values in order
        self.i = 0
        def dfs():
            # if the value is "N" return None
            if vals[self.i] == "N":
                self.i += 1
                return None        
            # else create the new node with the value
            node = TreeNode(int(vals[self.i]))
            self.i +=1
        # build recursively left subtree
        # build recusrively right subtree
            node.left = dfs()
            node.right = dfs()        
        # return root        
            return node
        
        return dfs()

