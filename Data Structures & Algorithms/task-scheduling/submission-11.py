import heapq
from collections import Counter, deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        # Construct max heap by task frequency
        task_counter = Counter(tasks)
        heap = []
        for task, count in task_counter.items():
            heapq.heappush(heap, (-count, task))

        cooldown_q = deque()
        cycle = 0

        while heap or cooldown_q:
            # free up the next available task on the queue
            if cooldown_q and cooldown_q[0][2] <= cycle:
                count, task, time_ready = cooldown_q.popleft()
                heapq.heappush(heap, (count, task))

            # Process most frequent element on heap. Add to cooldown queue if there are more
            # identical tasks left

            if heap:
                count, task = heapq.heappop(heap)
                if count < -1:
                    cooldown_q.append((count+1, task, cycle+n+1))
                cycle += 1
            else:
                cycle = cooldown_q[0][2]
            

        return cycle

  
                 





        
        