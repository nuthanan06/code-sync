# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        curr_1 = list1
        curr_2 = list2
        dummy = tail = ListNode()


        while curr_1 and curr_2:
            if curr_1.val >= curr_2.val:
                temp = curr_2.next
                dummy.next = curr_2
                curr_2 = temp
            else:
                temp = curr_1.next
                dummy.next = curr_1
                curr_1 = temp
            
            dummy = dummy.next
        
        if curr_1: 
            dummy.next = curr_1
        elif curr_2:
            dummy.next = curr_2

        return tail.next