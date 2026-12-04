from collections import Counter 
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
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