"""
[1,2,2,3,3,4,4,5] len = 8, groupSize = 4
"""
from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
    
        if len(hand) % groupSize:
            return False
            
        cnt = Counter(hand)
        hand.sort()
        iteration = len(hand) // groupSize
        for key, value in cnt.items():
            if cnt[key] > iteration:
                return False

        for num in hand:
            if cnt[num]:
                for n in range(num, num + groupSize):
                    if cnt[n]:
                        cnt[n] -= 1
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