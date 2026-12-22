# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        slow = fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        list1 = head
        list2 = slow.next
        slow.next = None

        # reverse the list2
        prev = None

        cur = list2

        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp

        list2 = prev
        
        while list2:
            tmp1, tmp2 = list1.next, list2.next
            list1.next = list2
            list2.next = tmp1
            list1 = tmp1
            list2 = tmp2
        


        #merge tail and slow
        #res = tail = ListNode()
#
        #while list1 and list2:
        #    tail.next = list1
        #    list1 = list1.next
        #    tail = tail.next
#
        #    tail.next = list2
        #    list2 = list2.next
        #    tail = tail.next
        #
        #if list1:
        #    tail.next = list1
#
        #if list2:
        #    tail.next = list2
        #
        #return res.next

        