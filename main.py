import sys

# Minimum spanning tree total weight, or -1 when disconnected.
# Input: n m, then m lines "u v w" with 0-based endpoints.
# Kruskal over one flat int array: edges are sorted as packed tuples
# built by zip, union-find uses path halving and union by size.
# The loop stops as soon as n-1 edges are taken, so dense inputs
# rarely scan the whole sorted list.
# Revised: single-vertex graphs answer 0 before any edge work.


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, m = data[0], data[1]
    if n <= 1:
        print(0)
        return
    body = data[2:2 + 3 * m]
    edges = sorted(zip(body[2::3], body[0::3], body[1::3]))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            break
    sys.stdout.write(str(total if taken == need else -1) + "\n")


if __name__ == "__main__":
    solve()
