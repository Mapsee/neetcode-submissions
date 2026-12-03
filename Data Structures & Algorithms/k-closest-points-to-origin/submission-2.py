class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        euclidean = lambda x, y: (x ** 2) + (y ** 2)
        
        def partition(l, r):
            x = points[r]
            pivot_coord = euclidean(x[0], x[1])
            i = l

            for j in range(l, r):
                coord = euclidean(points[j][0], points[j][1])
                if coord <= pivot_coord:
                    points[i], points[j] = points[j], points[i]
                    i += 1
            points[i], points[r] = points[r], points[i]

            return i
        
        if len(points) == 1:
            return points[0]
        
        l, r = 0, (len(points) - 1)

        i = partition(l, r)
        while i != k - 1:
            if i < k - 1:
                l = i + 1
            else:
                r = i - 1
            i = partition(l, r)
        
        return points[:k]
        
        