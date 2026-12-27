# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):

        def reverseLinkedList(start, end): 
            prev = None
            curr = tail = start

            while curr != end: 
                temp = curr.next
                curr.next = prev

                prev = curr
                curr = temp
            
            curr.next = prev
            return (curr, tail)
        
        start = head
        end = head
        counter = 1
        head_of_list = None
        prev_tail = None

        while end:
            if counter == k:
                temp = end.next
                curr_list, tail_list = reverseLinkedList(start, end)
                tail_list.next = temp

                if prev_tail:
                    prev_tail.next = curr_list
                else:
                    head_of_list = curr_list

                prev_tail = tail_list
                start = temp
                end = temp
                counter = 1
            else:
                end = end.next
                counter += 1

        return head_of_list