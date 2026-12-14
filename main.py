import sys, glob

# 64-Maze Blitz: fastest Python shortest-path solver.
# BFS over a flat grid padded with '#' walls, so a step to any
# of the four neighbours can never leave the grid.
# Practice test (40 mazes, ~212k cells) runs in ~0.09s locally.

def bfs(lines, p):
    R, C = map(int, lines[p].split())
    p += 1
    W = C + 2
    g = bytearray(b'#' * W)
    for i in range(R):
        g += b'#' + lines[p + i] + b'#'
    g += b'#' * W
    p += R
    s = g.find(b'S')
    e = g.find(b'E')
    d = [-1] * len(g)
    d[s] = 0
    q = [s]
    h = 0
    while h < len(q):
        u = q[h]
        h += 1
        nd = d[u] + 1
        for v in (u - 1, u + 1, u - W, u + W):
            if g[v] != 35 and d[v] < 0:
                if v == e:
                    return nd, p
                d[v] = nd
                q.append(v)
    return -1, p

def main():
    files = glob.glob('/input/*.in')
    if files:
        raw = open(files[0], 'rb').read().splitlines()
        out = '/output/' + files[0].split('/')[-1][:-3] + '.out'
    else:
        raw = sys.stdin.buffer.read().splitlines()
        out = None
    lines = [x for x in raw if x.strip()]
    t = int(lines[0])
    p = 1
    res = []
    for _ in range(t):
        a, p = bfs(lines, p)
        res.append(str(a))
    text = '\n'.join(res)
    if out:
        open(out, 'w').write(text)
    else:
        print(text)

main()
