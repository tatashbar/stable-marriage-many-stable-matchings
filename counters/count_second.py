# Counter B: a count of the stable matchings of a marriage instance written separately from counter A
# (definition of a blocking pair only; standard library only).
# Usage: python count_second.py <instance file> [<instance file> ...]
# Instance file: "men's lists (best first)" then "women's lists (best first)", lines "m<i>: ..." and "w<j>: ...".
import sys, re
def read(path):
    men, women, cur = [], [], None
    for line in open(path):
        if line.startswith("men"): cur = men; continue
        if line.startswith("women"): cur = women; continue
        m = re.match(r"\s*[mw]\d+:\s*(.*)", line)
        if m and cur is not None: cur.append([int(x) for x in m.group(1).split()])
    return men, women
def count(men, women):
    n = len(men)
    assert all(sorted(l) == list(range(n)) for l in men + women)
    mr = [[0] * n for _ in range(n)]; wr = [[0] * n for _ in range(n)]
    for i in range(n):
        for r, w in enumerate(men[i]): mr[i][w] = r
        for r, m in enumerate(women[i]): wr[i][m] = r
    wife = [-1] * n; husband = [-1] * n; total = 0
    def blocks(m, w):   # (m, w) blocking among already matched people
        return mr[m][w] < mr[m][wife[m]] and wr[w][m] < wr[w][husband[w]]
    def rec(m):
        nonlocal total
        if m == n: total += 1; return
        for w in range(n):
            if husband[w] != -1: continue
            wife[m] = w; husband[w] = m; ok = True
            for m2 in range(m):          # pairs (m, wife[m2]) and (m2, w) with earlier couples
                if blocks(m, wife[m2]) or blocks(m2, w): ok = False; break
            if ok: rec(m + 1)
            wife[m] = -1; husband[w] = -1
    rec(0); return total
for p in sys.argv[1:]:
    men, women = read(p); print(p.split("/")[-1], "n =", len(men), "stable matchings:", count(men, women), flush=True)
