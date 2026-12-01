# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        # what does it mean by removing the n-th node?
        
        cur = head
        l = 0 
        while cur:
            cur = cur.next
            l += 1
        s = l-n-1

        if s<0:
            return head.next
        
        cur = head
        cnt = 0 
        while cur:
            if s == cnt:
                cur.next = cur.next.next
                break 
            cur = cur.next
            cnt += 1
        return head


        # index = length - n
        # check index node and remove  
