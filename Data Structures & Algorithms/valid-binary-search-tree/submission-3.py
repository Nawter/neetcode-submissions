# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # BST have this condition values left < root < values right
       # if tree is empty return True
       if not root:
           return True
       # create a queue with root, leftBound and rightBound
       q = deque([(root,float("-inf"),float("inf"))])
       # while queue is not empty
       while q:
           # Pop an element from the queue
           node, left, right = q.popleft()

           # if node's value is not between the boundaries return False
           if not (left<node.val<right):
               return False

           # check if node.left exists then push
           if node.left:
               q.append((node.left,left,node.val))

           # check if node.right exists then push
           if node.right:
               q.append((node.right,node.val,right))

       return True