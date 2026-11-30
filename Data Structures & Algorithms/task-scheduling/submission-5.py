import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        latestEligible = {}
        heap = []

        for i, task in enumerate(tasks):
            if task in latestEligible:
                latestEligible[task] += (n + 1)
            else:
                latestEligible[task] = 1
            
            heapq.heappush(heap, (latestEligible[task], task))

        # Process tasks by earliest finishing times. If none is eligible during the current cycle, skip

        curCycle = 1

        while heap:
           
            earliestTaskStart, task = heap[0]

            if curCycle >= earliestTaskStart:
                heapq.heappop(heap)

            curCycle += 1

        return curCycle - 1

        