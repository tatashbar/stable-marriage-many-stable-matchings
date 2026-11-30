# Writes the instances in the layout of the file a357271_1.txt linked from OEIS A357271 (ranking tables,
# 1 = best; a table of pairs "rank the man gives the woman, rank the woman gives the man"; MiniZinc data).
# Usage (in the package folder): python tools/make_oeis_file.py oeis/a357271_proposed_instances.txt
# Before writing, every instance is counted again from the ranking tables (round trip).
import sys, os

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "..", "counters"))
from count_backtrack import read, count_stable

INSTANCES = [(9, "cert_n9_420.txt", 420, 365), (10, "cert_n10_1008.txt", 1008, 1000), (11, "cert_n11_1854.txt", 1854, 1690)]

HEAD = """/*
Example preference profiles for lower bounds on the maximum number of stable matchings
in the stable marriage problem of order n, described in the note:
"Instances of the stable marriage problem with 420 stable matchings at n = 9
and 1854 at n = 11"
Tohid Atashbar
2026-11-30

ranking tables (not preference lists), in the layout of the file of Ong, Ang, Ho, Eilers,
Marks and Buzi linked from A357271 (a357271_1.txt):
lb(9)=420 (previously 365 in that file; 330 in the data of A357271)
lb(10)=1008 (previously 1000 in the data of A357271)
lb(11)=1854 (previously 1690 in that file; 1231 in the data of A357271)

The value 1008 for order 10 was first made public by the GitHub user greedy-dog on 2026-11-27
(github.com/elder-plinius/V3R1T4S, pull requests 1256 and 1288). The order-10 profile below was
found independently; it is given so that the value can be checked from this file.

In each table of pairs, the entry in row i, column j is "a,b": man i ranks woman j as his
a-th choice, and she ranks him as her b-th choice (rows and columns are numbered from 1).

The assignments to n, rankWomen and rankMen allow this file to work with the MiniZinc
stable-marriage program of The MiniZinc Handbook (Listing 2.2.12, stable-marriage.mzn):
rankWomen[w][m] is the rank woman w gives man m, rankMen[m][w] the rank man m gives woman w.
Only the last instance is left outside a comment; to count another one, move the comment marks.

*/

"""


def ranks(pref, n):
    r = [[0] * n for _ in range(n)]
    for a in range(n):
        for k, b in enumerate(pref[a]):
            r[a][b] = k + 1
    return r


def prefs(rank, n):
    out = []
    for a in range(n):
        lst = [0] * n
        for b in range(n):
            lst[rank[a][b] - 1] = b
        out.append(lst)
    return out


def table(name, rows):
    return name + " =\n[" + "\n".join("| " + ", ".join(map(str, row)) + "," for row in rows)[:-1] + " |];\n"


out = [HEAD]
for k, (n, f, value, _) in enumerate(INSTANCES):
    n2, men, women = read(os.path.join(here, "..", "instances", f))
    assert n2 == n
    rm, rw = ranks(men, n), ranks(women, n)
    assert count_stable(n, prefs(rm, n), prefs(rw, n)) == value
    out.append("/* order %d example with %d SM\n" % (n, value))
    out.append("\n".join(" ".join("%d,%d" % (rm[i][j], rw[j][i]) for j in range(n)) for i in range(n)) + "\n*/\n")
    last = k == len(INSTANCES) - 1
    out.append(("" if last else "/*\n") + "n = %d;\n" % n + table("rankWomen", rw) + "\n" + table("rankMen", rm) + ("" if last else "*/\n\n"))
open(sys.argv[1], "w", newline="\n").write("".join(out))
print("wrote", sys.argv[1], [(n, v) for n, f, v, _ in INSTANCES])
