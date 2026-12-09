class CountSquares:

    def __init__(self):
        self.ptsCount = defaultdict(int)
        self.pts = []

    def add(self, point: List[int]) -> None:
        self.ptsCount[tuple(point)] += 1
        self.pts.append(point)

    def count(self, point: List[int]) -> int:
        res = 0
        px, py = point
        for x, y in self.pts:
            # diagonal computation ensure they're not equal, continue
            if (abs(py - y) != abs(px - x)) or x == px or y == py:
                continue
            # now we can compute squares and count them to result
            res += self.ptsCount.get((x, py), 0) * self.ptsCount.get((px, y), 0)
        return res
        
