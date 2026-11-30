# Counts the stable matchings of every instance in a file in the layout of the OEIS file a357271_1.txt:
# blocks "n = k;", "rankWomen = [| ... |];", "rankMen = [| ... |];" (ranking tables, 1 = best), whether or
# not a block stands inside a comment.  Each block is converted to preference lists and counted by counter A.
# Usage: python count_oeis_format.py <file>
# It can be run on oeis/a357271_proposed_instances.txt of this package and, as an outside control of the
# counter, on the file a357271_1.txt downloaded from https://oeis.org/A357271 (expected 81, 365, 1690, 7123,
# 27059 for orders 7, 9, 11, 13, 15).
import sys, re
from count_backtrack import count_stable

text = open(sys.argv[1]).read()
blocks = re.findall(r"n\s*=\s*(\d+)\s*;\s*rankWomen\s*=\s*\[(.*?)\]\s*;\s*rankMen\s*=\s*\[(.*?)\]\s*;", text, re.S)
assert blocks, "no instance found"
for n, rw, rm in blocks:
    n = int(n)

    def rows(s):
        r = [[int(x) for x in row.replace(",", " ").split()] for row in s.split("|") if row.strip()]
        assert len(r) == n and all(sorted(row) == list(range(1, n + 1)) for row in r), "not a ranking table"
        return r

    def prefs(rank):
        out = []
        for a in range(n):
            lst = [0] * n
            for b in range(n):
                lst[rank[a][b] - 1] = b
            out.append(lst)
        return out

    print("order %d: %d stable matchings" % (n, count_stable(n, prefs(rows(rm)), prefs(rows(rw)))), flush=True)
