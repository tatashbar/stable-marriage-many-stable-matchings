# Rebuilds the preference lists of an instance file from the word of exchanges printed in it, and compares
# them with the lists in the file.  Shows where the instance comes from; the bound itself does not depend on
# this (it is the count of the stable matchings of the lists).  Standard library only.
# Usage: python rebuild_from_word.py <instance file> [<instance file> ...]
#
# Start: man i holds woman i.  An event "a-b" exchanges the women held by the men a and b; an event
# "a-b-c" is a cyclic exchange: a receives the woman held by b, b the woman held by c, c the woman held by a
# (longer events alike).  An event is carried out only if no man receives a woman he has held before.
# Lists: every man ranks the women in the order in which he held them; every woman ranks the men who held her
# in the reverse order; agents never met come last, by number.
import sys, os, re

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "counters"))
from count_backtrack import read

for path in sys.argv[1:]:
    n, men, women = read(path)
    word = None
    for line in open(path):
        m = re.match(r"(?:event|swap) word:\s*(.*)", line)
        if m:
            word = [[int(x) for x in e.split("-")] for e in m.group(1).split()]
    assert word is not None, "no word in " + path
    p = list(range(n))
    men_hist = [[i] for i in range(n)]
    wom_hist = [[i] for i in range(n)]
    done = longer = 0
    for ev in word:
        r = len(ev)
        new = [p[ev[(t + 1) % r]] for t in range(r)]
        if len(set(ev)) != r or any(new[t] in men_hist[ev[t]] for t in range(r)):
            continue
        for t in range(r):
            p[ev[t]] = new[t]
            men_hist[ev[t]].append(new[t])
            wom_hist[new[t]].append(ev[t])
        done += 1
        longer += r > 2
    men2 = [h + [w for w in range(n) if w not in h] for h in men_hist]
    women2 = [h[::-1] + [m for m in range(n) if m not in h] for h in wom_hist]
    print("%s: n = %d, %d events carried out (%d of them cyclic exchanges of more than two men); lists rebuilt "
          "from the word equal the lists of the file: %s" % (path, n, done, longer, men2 == men and women2 == women))
