#!/usr/bin/env python3
"""Disjoint sparse table — O(1) range query for any associative op."""

class DisjointSparseTable:
    def __init__(self, arr, op=min):
        self.op = op; n = len(arr); self.lg = max(1, (n-1).bit_length())
        self.t = [list(arr) for _ in range(self.lg + 1)]
        for k in range(1, self.lg + 1):
            bs = 1 << k
            for m in range(bs >> 1, n, bs):
                self.t[k][m-1] = arr[m-1]
                for i in range(m-2, max(m-bs//2-1, -1), -1):
                    self.t[k][i] = op(arr[i], self.t[k][i+1])
                if m < n:
                    self.t[k][m] = arr[m]
                    for i in range(m+1, min(m+bs//2, n)):
                        self.t[k][i] = op(self.t[k][i-1], arr[i])
    def query(self, l, r):
        if l == r: return self.t[0][l]
        k = (l ^ r).bit_length()
        return self.op(self.t[k][l], self.t[k][r])

def main():
    import operator
    dst = DisjointSparseTable([3,1,4,1,5,9,2,6], min)
    print(f"RMQ [2,5] = {dst.query(2,5)}")

if __name__ == "__main__": main()
