# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None:
	        return False

        Cur1 = head
        Cur2 = head

        while Cur2 and Cur2.next:
            Cur1 = Cur1.next
            Cur2 = Cur2.next.next
            if Cur1 == Cur2:
                return True
        return False
