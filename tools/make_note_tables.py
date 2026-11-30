# Writes the two instance tables of the note (paper/instance_n9.tex, paper/instance_n11.tex) from the instance
# files, so that no entry of the tables is typed by hand.
# Usage (in the package folder): python tools/make_note_tables.py
import sys, os

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "..", "counters"))
from count_backtrack import read

BS = chr(92)
for n, f in ((9, "cert_n9_420.txt"), (11, "cert_n11_1854.txt")):
    n2, men, women = read(os.path.join(here, "..", "instances", f))
    assert n2 == n
    rows = [BS + "begin{tabular}{cl@{" + BS + "qquad}cl}", BS + "toprule",
            "man & his list of women & woman & her list of men" + BS + BS, BS + "midrule"]
    for i in range(n):
        rows.append("%d & %s & %d & %s" % (i, " ".join(map(str, men[i])), i, " ".join(map(str, women[i]))) + BS + BS)
    rows += [BS + "bottomrule", BS + "end{tabular}"]
    out = os.path.join(here, "..", "paper", "instance_n%d.tex" % n)
    open(out, "w", newline="\n").write("\n".join(rows) + "\n")
    print("wrote", os.path.relpath(out))
