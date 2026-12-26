# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        curr = head
        stack = []
        while curr:
            stack.append(curr) 
            curr = curr.next
        
        curr = None
        for _ in range(n):
            curr = stack.pop()
        
        if len(stack) > 0:
            stack[-1].next = curr.next
        
        if len(stack) == 0:
            return head.next
        return head