import sys
from collections import deque


def solve(text):
    it = iter(text.splitlines())
    nums = []
    rows_data = []
    # Parse lazily: first non-empty line is T
    lines = [ln.rstrip("\n") for ln in text.splitlines()]
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i >= len(lines):
        return ""
    t = int(lines[i].strip().split()[0])
    i += 1
    out = []
    for _ in range(t):
        while i < len(lines) and not lines[i].strip():
            i += 1
        if i >= len(lines):
            break
        r, c = map(int, lines[i].strip().split()[:2])
        i += 1
        grid = []
        for _ in range(r):
            row = lines[i] if i < len(lines) else ""
            i += 1
            grid.append(row.ljust(c, "#")[:c])
        out.append(str(shortest(grid, r, c)))
    return "\n".join(out) + ("\n" if out else "")


def shortest(g, r, c):
    s = e = None
    for x in range(r):
        for y in range(c):
            if g[x][y] == "S":
                s = (x, y)
            elif g[x][y] == "E":
                e = (x, y)
    if s is None or e is None:
        return -1
    q = deque([s])
    dist = {s: 0}
    while q:
        x, y = q.popleft()
        d = dist[(x, y)]
        if (x, y) == e:
            return d
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < r and 0 <= ny < c and (nx, ny) not in dist and g[nx][ny] != "#":
                dist[(nx, ny)] = d + 1
                q.append((nx, ny))
    return -1


def run_files():
    import os
    for base in ("input", "inputs", "."):
        if os.path.isdir(base):
            names = sorted(n for n in os.listdir(base)
                           if n.endswith((".in", ".txt")) and "out" not in n.lower())
            if names:
                os.makedirs("output", exist_ok=True)
                for n in names:
                    with open(os.path.join(base, n)) as f:
                        res = solve(f.read())
                    stem = n.rsplit(".", 1)[0]
                    for dest in (os.path.join("output", stem + ".out"),
                                 os.path.join("output", stem + ".txt")):
                        with open(dest, "w") as f:
                            f.write(res)
                return True
    return False


if __name__ == "__main__":
    data = sys.stdin.read() if not sys.stdin.isatty() else ""
    if data.strip():
        sys.stdout.write(solve(data))
    else:
        run_files()
