# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        summ = 0
        carry = 0
        new_list = tail = ListNode()
        while l1 and l2:
            new_list.next = ListNode((l1.val + l2.val + carry) % 10)
            carry = (l1.val + l2.val + carry) // 10

            l1 = l1.next
            l2 = l2.next
            new_list = new_list.next
        
        remaining = None
        if l1:
            remaining = l1
        elif l2:
            remaining = l2
        
        if remaining: 
            while remaining and carry == 1:
                new_list.next = ListNode((remaining.val + carry) % 10)
                carry = (remaining.val + carry) // 10
                remaining = remaining.next
                new_list = new_list.next
            
            if remaining:
                new_list.next = remaining
                prev = new_list
                curr = new_list.next
                while curr:
                    prev = curr
                    curr = curr.next

                new_list = prev

        if carry == 1: 
            new_list.next = ListNode(carry)
        
        return tail.next






        if carry == 1:
            new_list.next = ListNode(carry)
        
        
        return tail.next