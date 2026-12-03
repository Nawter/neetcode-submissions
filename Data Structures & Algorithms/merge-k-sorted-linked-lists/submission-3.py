# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # create an empty array nodes
        nodes = []
        # for each lst in lists
        ## trasverse each list
        ## append each value in nodes
        for lst in lists:
            while lst:
                nodes.append(lst.val)
                lst = lst.next
        # sort nodes
        nodes.sort()
        # create new list
        new_list = ListNode(0)
        # create a dummy head
        dummy = new_list
        # for each node in nodes
        ## create a new in the linked list
        ## use dummy head to attach new node to the list
        for node in nodes:
            dummy.next = ListNode(node)
            dummy = dummy.next
        
        # return the head of the new merged linked list
        return new_list.next