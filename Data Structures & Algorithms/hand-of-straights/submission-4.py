"""
[1,2,2,3,3,4,4,5] len = 8, groupSize = 4
{1:0, 2:0, 3:0, 4:0, 5:0}
[1,2,3,3,4,5,6,7]
{1:0, 2:0, 3:1, 4:0, 5:1, 6:1, 7:1}
"""
from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        hand.sort()

        cnt = Counter(hand)

        for num in hand:
            if cnt[num]:
                for i in range(num, num+groupSize):
                    if cnt[i]:
                        cnt[i] -= 1
                    else:
                        return False
        return True

    






        """
        hand.sort()

        n = len(hand)

        if n % groupSize != 0:
            return False
        
        cnt = Counter(hand)

        for num in hand:
            if cnt[num]:
                for i in range(num, num+groupSize):
                    if not cnt[i]:
                        return False
                    cnt[i] -= 1 

        return True       
        """