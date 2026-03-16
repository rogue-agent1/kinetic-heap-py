#!/usr/bin/env python3
"""Kinetic heap — priority queue where keys change linearly over time."""
import heapq

class KineticHeap:
    def __init__(self):
        self.items = {}  # id -> (a, b) representing value a*t + b
        self.next_id = 0
    def insert(self, a, b):
        """Insert element with value a*t + b at time t."""
        eid = self.next_id; self.next_id += 1
        self.items[eid] = (a, b); return eid
    def remove(self, eid):
        del self.items[eid]
    def query_min(self, t):
        """Return (id, value) of minimum element at time t."""
        best_id, best_val = None, float('inf')
        for eid, (a, b) in self.items.items():
            v = a * t + b
            if v < best_val: best_val = v; best_id = eid
        return best_id, best_val
    def certificate_time(self, id1, id2):
        """Time when element id1 overtakes id2 (id1 becomes smaller)."""
        a1, b1 = self.items[id1]; a2, b2 = self.items[id2]
        if a1 == a2: return float('inf') if b1 >= b2 else float('-inf')
        t = (b2 - b1) / (a1 - a2)
        return t

def main():
    kh = KineticHeap()
    e1 = kh.insert(1, 10)   # x(t) = t + 10
    e2 = kh.insert(-2, 20)  # x(t) = -2t + 20
    e3 = kh.insert(0, 5)    # x(t) = 5
    print(f"Min at t=0: {kh.query_min(0)}")
    print(f"Min at t=5: {kh.query_min(5)}")
    print(f"Min at t=10: {kh.query_min(10)}")

if __name__ == "__main__": main()
