import sys, glob

def solve_one(lines, pos):
    # lines[pos] is "R C", next R lines are the grid rows
    r_s, c_s = lines[pos].split()
    R = int(r_s); C = int(c_s)
    pos += 1
    # Pad the grid with walls so neighbours never need bounds checks.
    W = C + 2
    wall = b'#' * W
    grid = bytearray(wall)
    for i in range(R):
        grid += b'#' + lines[pos + i] + b'#'
    grid += wall
    pos += R
    S = grid.find(b'S')
    E = grid.find(b'E')
    # Distance array: -1 = unvisited. BFS layer by layer.
    dist = [-1] * len(grid)
    dist[S] = 0
    q = [S]
    head = 0
    up = -W
    down = W
    grid_local = grid
    dist_local = dist
    append = q.append
    while head < len(q):
        u = q[head]; head += 1
        du = dist_local[u] + 1
        # Inline the four neighbours (no tuple allocation per cell).
        v = u - 1
        if grid_local[v] != 35 and dist_local[v] < 0:
            if v == E:
                return du, pos
            dist_local[v] = du; append(v)
        v = u + 1
        if grid_local[v] != 35 and dist_local[v] < 0:
            if v == E:
                return du, pos
            dist_local[v] = du; append(v)
        v = u + up
        if grid_local[v] != 35 and dist_local[v] < 0:
            if v == E:
                return du, pos
            dist_local[v] = du; append(v)
        v = u + down
        if grid_local[v] != 35 and dist_local[v] < 0:
            if v == E:
                return du, pos
            dist_local[v] = du; append(v)
    return -1, pos

def main():
    g = glob.glob('/input/*.in')
    if g:
        data = open(g[0], 'rb').read().splitlines()
        out_name = '/output/' + g[0].split('/')[-1][:-3] + '.out'
    else:
        data = sys.stdin.buffer.read().splitlines()
        out_name = None
    # Skip blank lines (sample input may contain them; grading input has none).
    lines = [x for x in data if x.strip()]
    t = int(lines[0])
    pos = 1
    answers = []
    for _ in range(t):
        ans, pos = solve_one(lines, pos)
        answers.append(str(ans))
    text = '\n'.join(answers)
    if out_name:
        open(out_name, 'w').write(text)
    else:
        print(text)

main()
