class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        li = [(math.sqrt((x)**2 + (y)**2)) for x,y in points]
        heapq.heapify(li)
        res = []

        for i in range(k):
            res.append(heapq.heappop(li))

        r = []
        for x,y in points:
            if (math.sqrt((x)**2 + (y)**2)) in res:
                r.append([x,y])

        return r