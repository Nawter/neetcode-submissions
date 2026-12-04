# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
       
        # create dummy pointer
        # trasverse all nodes into an array
        # create a remove index len(nodes) -n
        # if index is zero return head.next
        # point next-1 to next
        # return dummy.next
        dummy = ListNode(0, head)
        nodes = []
        curr = head
        while curr:
            nodes.append(curr)
            curr = curr.next
        
        remove_index = len(nodes)-n
        if remove_index == 0:
            return head.next
        
        nodes[remove_index-1].next = nodes[remove_index].next

        return nodes[0]

        







        