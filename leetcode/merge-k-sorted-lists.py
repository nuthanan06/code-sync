# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeKLists(self, lists):
        def sort2Lists(list1, list2): 
            newList = tail = ListNode()
            while list1 and list2:
                if list1.val < list2.val: 
                    newList.next = list1
                    list1 = list1.next
                    newList = newList.next
                
                else: 
                    newList.next = list2
                    list2 = list2.next
                    newList = newList.next
                
            if list2:
                newList.next = list2
            if list1:
                newList.next = list1
            
            return tail.next
        
        def recurse(lists):
            if len(lists) == 0: 
                return [None]
            if len(lists) == 1:
                return lists[0]
            if len(lists) == 2: 
                return sort2Lists(lists[0], lists[1])
            
            mid = len(lists) // 2
            list1 = recurse(lists[0:mid+1])
            list2 = recurse(lists[mid+1:len(lists)])

            return sort2Lists(list1, list2)
        
        if len(lists) == 0: 
            return None
        return recurse(lists)