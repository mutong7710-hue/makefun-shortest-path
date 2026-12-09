"""Fastest exact single-source shortest paths for large sparse graphs.

Reads the single case in /input, writes answers to /output. Queries are
grouped by source; one Dijkstra run per distinct source, stopping as soon
as every target asked from that source is settled. Input is parsed with a
single map(int, split) pass and adjacency is flat lists of (node, weight).
"""

import heapq
import os


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u, v, w = nums[i], nums[i + 1], nums[i + 2]
        if u != v:  # a self-loop can never shorten a path
            adj[u].append((v, w))
        i += 3
    by_source = {}
    order = []
    for _ in range(q):
        s, t = nums[i], nums[i + 1]
        i += 2
        if s not in by_source:
            by_source[s] = []
        by_source[s].append(t)
        order.append((s, t))
    answers = {}
    push = heapq.heappush
    pop = heapq.heappop
    for s, targets in by_source.items():
        want = set(targets)
        found = {}
        if s in want:
            found[s] = 0
            want.discard(s)
        dist = {s: 0}
        heap = [(0, s)]
        while heap and want:
            d, u = pop(heap)
            if d != dist.get(u):
                continue
            if u in want:
                found[u] = d
                want.discard(u)
                if not want:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist.get(v, 1 << 62):
                    dist[v] = nd
                    push(heap, (nd, v))
        for t in targets:
            answers[(s, t)] = found.get(t, -1)
    return "\n".join(str(answers[key]) for key in order) + "\n"


def main():
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_name), "w") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
