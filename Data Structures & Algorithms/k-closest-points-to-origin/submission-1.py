class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []

        for point in points:
            distance = point[0]**2 + point[1]**2
            max_heap.append((-distance, point))

        heapq.heapify(max_heap)

        while len(max_heap) > k:
            heapq.heappop(max_heap)

        solution = []
        for distance, point in max_heap:
            solution.append(point)

        return solution