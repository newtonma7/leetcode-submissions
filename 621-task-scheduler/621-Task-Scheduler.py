import heapq
from collections import deque, Counter

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        '''
        u:

        m:
        p:
        '''

        counts = Counter(tasks)
        hp = list(counts.values())
        heapq.heapify_max(hp)

        time = 0
        q = deque()
        while hp or q:
            time += 1

            if hp:
                curr = heapq.heappop_max(hp)
                if curr-1 > 0:
                    q.append((curr - 1, time + n))

            if q and q[0][1] == time:
                putback = q.popleft()
                heapq.heappush_max(hp, putback[0])
        return time
            