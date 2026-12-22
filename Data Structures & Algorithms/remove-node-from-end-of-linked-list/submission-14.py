# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = tail = ListNode()

        tail.next = cur = head
        l = 0
        while cur:
            cur = cur.next
            l += 1
        
        i = -1
        while tail:
            if (l-n-1) == i:
                tail.next = tail.next.next
                i += 2
                break
            else:
                tail = tail.next
                i += 1
        
        return dummy.next