# Fast exact shortest-path solver for grid mazes (BFS over a flat grid).
import os
import sys
from collections import deque


def solve(data: bytes) -> str:
    it = iter(data.split())
    try:
        t = int(next(it))
    except StopIteration:
        return ""
    out = []
    for _ in range(t):
        try:
            r = int(next(it)); c = int(next(it))
        except StopIteration:
            break
        rows = [next(it) for _ in range(r)]
        start = goal = -1
        grid = bytearray()
        for i, row in enumerate(rows):
            grid += row
            s = row.find(b"S")
            if s >= 0:
                start = i * c + s
            e = row.find(b"E")
            if e >= 0:
                goal = i * c + e
        if start < 0 or goal < 0:
            out.append("-1")
            continue
        dist = [-1] * (r * c)
        dist[start] = 0
        q = deque([start])
        wall = 35  # '#'
        while q:
            cur = q.popleft()
            if cur == goal:
                break
            d = dist[cur] + 1
            x = cur % c
            if x > 0:
                nb = cur - 1
                if dist[nb] < 0 and grid[nb] != wall:
                    dist[nb] = d; q.append(nb)
            if x + 1 < c:
                nb = cur + 1
                if dist[nb] < 0 and grid[nb] != wall:
                    dist[nb] = d; q.append(nb)
            nb = cur - c
            if nb >= 0 and dist[nb] < 0 and grid[nb] != wall:
                dist[nb] = d; q.append(nb)
            nb = cur + c
            if nb < r * c and dist[nb] < 0 and grid[nb] != wall:
                dist[nb] = d; q.append(nb)
        out.append(str(dist[goal]))
    return "\n".join(out) + ("\n" if out else "")


def main() -> None:
    if os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        for name in sorted(os.listdir("/input")):
            if name.endswith(".in"):
                with open(os.path.join("/input", name), "rb") as f:
                    result = solve(f.read())
                with open(os.path.join("/output", name[:-3] + ".out"), "w") as f:
                    f.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
