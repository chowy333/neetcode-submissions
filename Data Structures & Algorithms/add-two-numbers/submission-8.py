# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        n1 = n2 = ""

        cur1 = l1
        cur2 = l2

        while cur1:
            n1 += str(cur1.val)
            cur1 = cur1.next
        
        while cur2:
            n2 += str(cur2.val)
            cur2 = cur2.next
        
        n1 = n1[::-1]
        n2 = n2[::-1]

        res = int(n1) + int(n2)

        res = str(res)[::-1]

        l = len(res)
        dummy = tail = ListNode(val = int(res[0]))
        
        for i in range(1, l):
            new_Node = ListNode(val = int(res[i]))
            tail.next = new_Node
            tail = tail.next

        return dummy

