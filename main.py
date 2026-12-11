"""Minimum spanning tree solver (Kruskal + union-find), Python 3.13 stdlib only.

Reads one case from /input/<id>.in and writes its answer to
/output/<id>.out. Locally, without /input, it reads stdin and writes stdout.

Input: first line n m, then m lines u v w (undirected edge between
vertices u and v, numbered 0 to n - 1, of weight w, 0 <= w < 2**62).
Output: one line, the total weight of a minimum spanning tree, or -1
when the graph is not connected. A graph of one vertex is connected
and its answer is 0. All arithmetic is exact integer arithmetic --
answers can pass 2**63, so no floats anywhere.

Speed notes: edges are parsed in one bulk split, sorted once by weight,
and the union-find roots are found inline (path halving, union by size)
with the parent/size lists bound to locals, so no per-edge call overhead.
The loop stops the moment n - 1 tree edges are taken.
"""

import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    # Self-loops can never join a spanning tree; drop them while building.
    edges = sorted((w, u, v) for w, u, v in zip(ws, us, vs) if u != v)
    par = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    names = []
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        case_id = name[:-3]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        answer = solve(data)
        try:
            os.makedirs("/output", exist_ok=True)
            with open(os.path.join("/output", case_id + ".out"), "w") as fh:
                fh.write(str(answer) + "\n")
        except OSError:
            sys.stdout.write(str(answer) + "\n")
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
