from collections import Counter, deque
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        taskCounter = Counter(tasks)
        heap = []
        cooldown_q = deque()
        cycle = 0

        for task, freq in taskCounter.items():
            heapq.heappush(heap, (-freq, task))

        while heap or cooldown_q:

            # Jump over idle cycles
            if not heap:
                cycle = max(cycle, cooldown_q[0][2])


            # Release tasks on cooldown queue
            if cooldown_q:
                if cycle >= cooldown_q[0][2]:
                    inverse_freq, task, time = cooldown_q.popleft()
                    heapq.heappush(heap, (inverse_freq, task))

            # Process most frequent task on heap
            if heap:                
                inverse_freq, task = heapq.heappop(heap)
                if inverse_freq + 1 < 0:
                    cooldown_q.append((inverse_freq+1, task, cycle+n+1))


            cycle += 1

            
        return cycle

        