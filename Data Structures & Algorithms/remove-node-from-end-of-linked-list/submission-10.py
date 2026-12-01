# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        # what does it mean by removing the n-th node?
        
        l = 0
        cur = head
        # check length
        while cur:
            cur = cur.next
            l += 1

        cnt = 0
        s = l-n-1
        cur = head

        if s < 0:   
            return head.next
        else:
            while cur:
                if cnt == s:
                    cur.next = cur.next.next
                    break

                cur = cur.next
                cnt += 1
       
        return head


        # index = length - n
        # check index node and remove  
