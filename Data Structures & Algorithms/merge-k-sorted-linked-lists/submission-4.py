# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        nodes = []

        for lst in lists:
            while lst:
                nodes.append(lst.val)
                lst = lst.next
        
        nodes.sort()

        new_list = ListNode(0)
        dummy = new_list

        for node in nodes:
            tmp = ListNode(node)
            dummy.next = tmp
            dummy = dummy.next
            
        return new_list.next

            
