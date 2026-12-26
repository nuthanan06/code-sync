"""
# Definition for a Node.
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution(object):
    def copyRandomList(self, head):
        node_mapping = {}
        new = round2 = round3 = Node(0)
        curr = head

        while curr: 
            new.next = Node(curr.val)
            new = new.next

            node_mapping[curr] = new
            curr = curr.next
        
        new_curr = head
        round2 = round2.next
        while new_curr:
            if new_curr.random:
                round2.random = node_mapping[new_curr.random]
            else:
                new_curr.random = None
            
            new_curr = new_curr.next
            round2 = round2.next
        
        return round3.next