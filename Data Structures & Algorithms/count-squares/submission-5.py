from collections import defaultdict
class CountSquares():
    def __init__(self):
        self.points = defaultdict(int)
    def add(self, point): # should be treated as separate point even though it's same
        self.points[tuple(point)] += 1

    def count(self, q_point)->int: # how many squares   
            qx = q_point[0]
            qy = q_point[1]
            res = 0

            for p, cnt in self.points.items():
                px = p[0]
                py = p[1]

                if px == qx and py == qy:
                    continue

                if abs(px-qx) == abs(py-qy):
                    if (px, qy) in self.points and (qx, py) in self.points:
                        num_rec = self.points[(px, qy)] * self.points[(qx, py)] * self.points[(px, py)]
                        res += num_rec
            return res