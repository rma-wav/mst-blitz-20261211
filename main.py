#!/usr/bin/env python3
"""Fast exact minimum spanning tree (MST) solver.

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree, or -1 when the graph is not connected.

Grading mode (make.fun program/v1): the graph is the single ``*.in`` file
in ``/input``; the answer goes to ``/output/<id>.out``. Standard input is
closed and standard output is not read in grading, so this program never
relies on either there.

Local mode: when ``/input`` holds no ``.in`` file, the graph is read from
standard input and the answer is written to standard output, so the same
file can be exercised directly (``python3 main.py < case.in``).

Input format: the first line holds ``n`` (vertices) and ``m`` (edges);
each of the next ``m`` lines holds ``u v w`` — an undirected edge between
vertices ``u`` and ``v`` (0-based) of weight ``w``, ``0 <= w < 2**62``.
Loops and repeated edges may occur; equal weights are common. The answer
is one line: the exact MST total weight (arbitrary precision, it can pass
2**63), or -1 when the graph is not connected. A one-vertex graph is
connected and its answer is 0.

Algorithm: Kruskal's algorithm — sort the edges by weight, then take an
edge whenever it joins two different components (iterative union-find
with path halving and union by size). Exact integer arithmetic throughout:
weights are never read as floats, never truncated, and the total is a
plain Python int, so answers past 2**63 stay exact.

Speed: parsing and sorting are done with C-level builtins (``bytes.split``,
``map(int, ...)``, ``list.sort`` on ``(weight, u, v)`` tuples); only the
union-find scan runs in Python, and it stops as soon as ``n - 1`` tree
edges are taken. Deterministic: the same input always yields the same
bytes.
"""

import os
import sys

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def find_input():
    """Return the path of the single .in file in /input, or None."""
    try:
        names = sorted(os.listdir(INPUT_DIR))
    except OSError:
        return None
    for name in names:
        if name.endswith(".in"):
            return os.path.join(INPUT_DIR, name)
    return None


def mst_total(nums):
    """MST total weight for the parsed integer list, or -1 if disconnected.

    ``nums`` is [n, m, u, v, w, ...] — exactly 2 + 3*m integers.
    """
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m == 0:
        return -1
    if m < n - 1:
        # Fewer than n - 1 edges can never join n vertices.
        return -1
    # (weight, u, v) tuples, sorted by weight (then u, then v).
    # Slicing and zip run in C, so building the list costs little.
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Find u's root, with path halving.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        # Find v's root, with path halving.
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            # Union by size: attach the smaller tree under the larger.
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    in_path = find_input()
    if in_path is not None:
        with open(in_path, "rb") as f:
            raw = f.read()
        stem = os.path.basename(in_path)[:-3]  # strip ".in"
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        out_path = os.path.join(OUTPUT_DIR, stem + ".out")
        answer = mst_total(list(map(int, raw.split())))
        with open(out_path, "w") as f:
            f.write(str(answer))
            f.write("\n")
    else:
        answer = mst_total(list(map(int, sys.stdin.buffer.read().split())))
        sys.stdout.write(str(answer))
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()
