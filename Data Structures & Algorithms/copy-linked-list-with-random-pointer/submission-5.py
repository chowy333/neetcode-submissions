"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        # make memory first
        OldtoCopy = {None:None}

        cur = head
        while cur:
            copy = Node(cur.val)
            OldtoCopy[cur] = copy
            cur = cur.next
            
        # do the pointers
        cur = head
        while cur:
            copy = OldtoCopy[cur]
            copy.next = OldtoCopy[cur.next]
            copy.random = OldtoCopy[cur.random]
            cur = cur.next
        
        return OldtoCopy[head]