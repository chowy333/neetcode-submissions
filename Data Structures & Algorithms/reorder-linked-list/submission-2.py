# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        #split half
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next
        slow.next = None

        # reverse
        prev = None
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        
        # merge
        head
        prev 

        tail = dummy = ListNode()

        dummy.next = head

        while head or prev:
            if head:
                temp = head.next
                tail.next = head
                tail = tail.next
                head = temp
            if prev:
                temp = prev.next
                tail.next = prev
                tail = tail.next
                prev = temp
        
        tail.next= None
            



        ## find the middle pointer
        #slow, fast = head, head.next
        #while fast and fast.next:
        #    slow = slow.next
        #    fast = fast.next.next 
        #
        #second_half = slow.next
        #slow.next = None
       #
        ## reverse
        #prev = None
        #cur = second_half
        #while cur:
        #    temp = cur.next # cur
        #    cur.next = prev
        #    prev = cur
        #    cur = temp 
        #
#
        ## merge
        #cur1 = head
        #cur2 = prev 
#
        #tail = dummy = ListNode()
#
        #dummy.next = cur1
#
        #while cur1 or cur2:
        #    if cur1:
        #        temp = cur1.next
        #        tail.next = cur1
        #        tail = tail.next
        #        cur1 = temp
        #    if cur2:
        #        temp = cur2.next
        #        tail.next = cur2
        #        tail = tail.next
        #        cur2 = temp
        #tail.next = None

                


        


