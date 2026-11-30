# Counter A: number of stable matchings of a marriage instance, by backtracking over the men.
# Uses only the definition of a blocking pair.  Standard library only.
# Usage: python count_backtrack.py <instance file> [<instance file> ...]
#
# Instance file: a section "men's lists (best first):" with lines "m<i>: w w w ..." and a section
# "women's lists (best first):" with lines "w<j>: m m m ..."; agents are numbered from 0.
# A matching is stable when no man m and woman w prefer each other to their partners.
import sys, re


def read(path):
    men, women, cur = [], [], None
    for line in open(path):
        if line.startswith("men's lists"):
            cur = men
        elif line.startswith("women's lists"):
            cur = women
        else:
            m = re.match(r"\s*[mw](\d+):\s*(.*)", line)
            if m and cur is not None:
                assert int(m.group(1)) == len(cur), "lists out of order"
                cur.append([int(x) for x in m.group(2).split()])
    n = len(men)
    assert len(women) == n and all(sorted(l) == list(range(n)) for l in men + women), "not complete strict lists"
    return n, men, women


def count_stable(n, men, women):
    mr = [[0] * n for _ in range(n)]            # mr[m][w] = position of w in the list of m (0 = best)
    wr = [[0] * n for _ in range(n)]
    for m in range(n):
        for r, w in enumerate(men[m]):
            mr[m][w] = r
    for w in range(n):
        for r, m in enumerate(women[w]):
            wr[w][m] = r
    wife = [-1] * n
    husband = [-1] * n
    count = 0

    def rec(m):
        nonlocal count
        if m == n:
            count += 1
            return
        for w in range(n):
            if husband[w] != -1:
                continue
            ok = True
            for m2 in range(m):                 # the couples already formed
                w2 = wife[m2]
                if (mr[m][w2] < mr[m][w] and wr[w2][m] < wr[w2][m2]) or (mr[m2][w] < mr[m2][w2] and wr[w][m2] < wr[w][m]):
                    ok = False
                    break
            if ok:
                wife[m] = w
                husband[w] = m
                rec(m + 1)
                wife[m] = -1
                husband[w] = -1

    rec(0)
    return count


if __name__ == "__main__":
    for p in sys.argv[1:]:
        n, men, women = read(p)
        print("%s: n = %d, stable matchings (backtracking): %d" % (p, n, count_stable(n, men, women)), flush=True)
