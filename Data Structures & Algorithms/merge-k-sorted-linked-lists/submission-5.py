# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # create a new list called nodes
        nodes = []
        # for each lst in lists
        # transverse the lst and append it each node to nodes
        for lst in lists:
            while lst:
                nodes.append(lst.val)
                lst = lst.next

        # sort the array
        nodes.sort()
        # create a new_list using ListNode
        new_list = ListNode(0)
        # create dummy pointing to the new_list
        dummy = new_list

        # for each node in nodes
        ## create a new node
        ## made dummy.next point at
        ## traverse using dummy.next
        for node in nodes:
            dummy.next = ListNode(node)
            dummy = dummy.next


        return new_list.next

            
