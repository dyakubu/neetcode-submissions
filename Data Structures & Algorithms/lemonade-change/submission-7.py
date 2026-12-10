class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:

        fives = 0
        tens = 0

        for bill in bills:
            if bill == 20:
                if not fives:
                    return False
                elif tens > 0:
                    tens -= 1
                    fives -= 1
                elif fives < 3:
                    return False
                else:
                    fives -= 3
            
            if bill == 10:
                if not fives:
                    return False
                tens += 1
                fives -= 1


            if bill == 5:
                fives += 1

        return True
            
        