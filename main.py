import os
from bisect import bisect_right

INF = 1 << 62


def dp_capacity(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        add = v.__add__
        dp[w:] = list(map(max, dp[w:], map(add, dp[:W + 1 - w])))
    return dp[W]


def dp_value(items, tv, W):
    dp = [INF] * (tv + 1)
    dp[0] = 0
    for w, v in items:
        add = w.__add__
        dp[v:] = list(map(min, dp[v:], map(add, dp[:tv + 1 - v])))
    best = 0
    for x in range(tv, -1, -1):
        if dp[x] <= W:
            best = x
            break
    return best


def mitm(items, W):
    h = len(items) >> 1
    A = items[:h]
    B = items[h:]
    sums = [(0, 0)]
    for w, v in A:
        sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= W]
    sums.sort()
    ws = []
    vs = []
    best = -1
    for sw, sv in sums:
        if sv > best:
            best = sv
            ws.append(sw)
            vs.append(sv)
    ans = 0
    subs = [(0, 0)]
    for w, v in B:
        subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= W]
    for sw, sv in subs:
        i = bisect_right(ws, W - sw) - 1
        if i >= 0:
            t = sv + vs[i]
            if t > ans:
                ans = t
    return ans


def pareto(items, W):
    # Exact fallback: keep non-dominated (weight, value) pairs.
    fr = [(0, 0)]
    for w, v in items:
        add = [(sw + w, sv + v) for sw, sv in fr if sw + w <= W]
        if not add:
            continue
        merged = sorted(fr + add)
        new = []
        best = -1
        for sw, sv in merged:
            if sv > best:
                best = sv
                new.append((sw, sv))
        fr = new
    return fr[-1][1]


def solve_case(items, W):
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    n = len(usable)
    if n == 0:
        return 0
    tw = 0
    tv = 0
    for w, v in usable:
        tw += w
        tv += v
    if tw <= W:
        return tv
    cap = n * W if n * W <= 2000000 else None
    val = n * tv if n * tv <= 2000000 else None
    mit = (1 << (n // 2 + 1)) * 20 if n <= 34 else None
    costs = [(c, k) for c, k in ((cap, 0), (val, 1), (mit, 2)) if c is not None]
    if not costs:
        return pareto(usable, W)
    kind = min(costs)[1]
    if kind == 0:
        return dp_capacity(usable, W)
    if kind == 1:
        return dp_value(usable, tv, W)
    return mitm(usable, W)


def main():
    inp = os.listdir('/input')[0]
    with open('/input/' + inp, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    t = nums[0]
    i = 1
    out = []
    for _ in range(t):
        n0 = nums[i]
        W = nums[i + 1]
        i += 2
        items = []
        for _ in range(n0):
            items.append((nums[i], nums[i + 1]))
            i += 2
        out.append(str(solve_case(items, W)))
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + inp[:-3] + '.out', 'wb') as f:
        f.write(('\n'.join(out) + '\n').encode())


if __name__ == '__main__':
    main()
