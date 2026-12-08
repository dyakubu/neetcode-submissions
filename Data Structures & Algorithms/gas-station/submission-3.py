class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        # Not enough gas for the circuit. Terminate
        if sum(gas) < sum(cost):
            return -1

        # If we get here, we are guaranteed that there is enough gas from one
        # gas station at least. Now we just need to find it
         
        tank = 0
        result = 0
        for i in range(len(gas)):
            tank += gas[i] - cost[i]
            if tank < 0:
                tank = 0
                result = i + 1
        return result


        