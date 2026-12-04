# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # **** brute force solution
        # trasverse all nodes into an array
        # create a remove index len(nodes) -n
        # if index is zero return head.next
        # point next-1 to next
        # ***** two pointer solution with dummy pointer
        # dummy pointer, right loop to n
        # left and right trasverse left to node to remove, and right to the end
        # 


        # nodes = []
        # curr = head
        # while curr:
        #     nodes.append(curr)
        #     curr = curr.next
        
        # remove_index = len(nodes)-n
        # if remove_index == 0:
        #     return head.next
        
        # nodes[remove_index-1].next = nodes[remove_index].next

        # return nodes[0]

        dummy = ListNode(0,head)

        left, right = dummy, head

        for _ in range(n):
            right = right.next
        
        while right:
            left = left.next
            right = right.next
        
        left.next = left.next.next

        return dummy.next






        