# Counter C: number of stable matchings of a marriage instance by plain enumeration of ALL n! matchings.
# No pruning: every matching is generated and then tested against the definition of a blocking pair.
# Needs numpy; uses numba if it is installed (without numba, n = 11 takes hours; n = 9 about ten minutes).
# Usage: python count_bruteforce.py <instance file> [<instance file> ...]
# Instance file: as for count_backtrack.py (sections "men's lists (best first):", "women's lists (best first):").
import sys, re, time
import numpy as np

try:
    from numba import njit
except ImportError:                              # plain Python fallback
    def njit(*args, **kwargs):
        if len(args) == 1 and callable(args[0]):
            return args[0]
        return lambda f: f


def read(path):
    rows = {"m": [], "w": []}
    for line in open(path):
        m = re.match(r"\s*([mw])(\d+):\s*([\d ]+)$", line.rstrip())
        if m:
            assert int(m.group(2)) == len(rows[m.group(1)])
            rows[m.group(1)].append([int(x) for x in m.group(3).split()])
    n = len(rows["m"])
    assert len(rows["w"]) == n
    for l in rows["m"] + rows["w"]:
        assert sorted(l) == list(range(n))
    return n, np.array(rows["m"], np.int64), np.array(rows["w"], np.int64)


@njit(cache=True)
def count_all(n, mr, wr):
    """mr[m, w], wr[w, m]: positions in the lists (0 = best).  Returns (stable matchings, matchings tested)."""
    perm = np.arange(n)                          # perm[m] = wife of man m
    c = np.zeros(n, np.int64)                    # counters of Heap's algorithm
    husband = np.zeros(n, np.int64)
    stable = 0
    tested = 0
    i = 0
    while True:
        if i == 0:                               # a new matching is in perm: test it
            tested += 1
            for m in range(n):
                husband[perm[m]] = m
            ok = True
            for m in range(n):
                wm = perm[m]
                for w in range(n):
                    if mr[m, w] < mr[m, wm] and wr[w, m] < wr[w, husband[w]]:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                stable += 1
            i = 1
        if i >= n:
            break
        if c[i] < i:
            if i % 2 == 0:
                t = perm[0]; perm[0] = perm[i]; perm[i] = t
            else:
                t = perm[c[i]]; perm[c[i]] = perm[i]; perm[i] = t
            c[i] += 1
            i = 0
        else:
            c[i] = 0
            i += 1
    return stable, tested


if __name__ == "__main__":
    for p in sys.argv[1:]:
        n, men, women = read(p)
        mr = np.zeros((n, n), np.int64)
        wr = np.zeros((n, n), np.int64)
        for a in range(n):
            for r in range(n):
                mr[a, men[a, r]] = r
                wr[a, women[a, r]] = r
        t0 = time.time()
        stable, tested = count_all(n, mr, wr)
        fact = 1
        for k in range(2, n + 1):
            fact *= k
        assert tested == fact, "not all matchings were generated"
        print("%s: n = %d, all %d matchings tested, stable matchings (brute force): %d  (%.0f s)"
              % (p, n, tested, stable, time.time() - t0), flush=True)
