class CountSquares:

    def __init__(self):
        self.data_points = defaultdict(int)
        self.l = []
    def add(self, point: List[int]) -> None:
        self.data_points[tuple(point)] += 1 
        self.l.append(point)
    def count(self, point: List[int]) -> int:
        res = 0
        px, py = point
        for x, y in self.l:
            # find diagonal first
            if abs(px-x) != abs(py-y) or x == px or y == py:
                continue
            res += self.data_points[(x, py)] * self.data_points[(px, y)]

        return res