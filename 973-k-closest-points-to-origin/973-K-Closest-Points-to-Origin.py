import heapq
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        '''
        u:
            how to generate k list of closest points to 0,0?
        m:
        p:
            use a min heap after calculating the euclidean distance
        '''

        heap = []

        for pt in points:
            dist = (pt[0] ** 2) + (pt[1] ** 2)
            heapq.heappush(heap, (dist, pt))

        ans = []

        for i in range(k):
            ans.append(heapq.heappop(heap)[1])
        return ans
