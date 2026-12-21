# Instances of the stable marriage problem with 420 stable matchings at n = 9 and 1854 at n = 11

Tohid Atashbar. Version v1.1, 30 November 2026. Preliminary draft; not yet peer reviewed.

Archived on Zenodo: https://doi.org/10.5281/zenodo.24670370 (all versions). Version 1.1: https://doi.org/10.5281/zenodo.24671970 . Version 1.0: https://doi.org/10.5281/zenodo.24670371 .

Version 1.1 (30 November 2026) changes only the wording of the section "How this work was carried out": The Studio is now named in its first sentence. No statement, proof, number, certificate or program has changed. One sentence on a pull request elsewhere was brought up to date (it was withdrawn).

## Contents

| Path | Content |
|---|---|
| `paper/il_core_note.pdf` | The note (5 pages). |
| `paper/il_core_note.tex`, `paper/instance_n9.tex`, `paper/instance_n11.tex` | LaTeX source. The two instance tables are written from the instance files by `tools/make_note_tables.py`. Build with `pdflatex il_core_note.tex`, run twice (with MiKTeX add `--disable-installer`). |
| `instances/cert_n9_420.txt`, `instances/cert_n11_1854.txt` | The two instances of the note: preference lists of the men and of the women (best first, agents numbered from 0), the word of exchanges they come from, and the count. |
| `instances/cert_n10_1008.txt` | An instance of size 10 with 1008 stable matchings. Not claimed here: see "What is claimed" below. |
| `counters/` | Three programs that count the stable matchings of an instance file, and one that reads the layout of the OEIS file. |
| `oeis/a357271_proposed_instances.txt` | The three instances as ranking tables, in the layout of the file `a357271_1.txt` linked from OEIS A357271. |
| `tools/` | `rebuild_from_word.py` (rebuilds the lists from the word printed in an instance file), `make_oeis_file.py`, `make_note_tables.py`. |
| `LICENSE` | Licences: CC BY 4.0 for the paper and data, MIT for code. |

## What is claimed

Let M(n) be the largest number of stable matchings of an instance of the stable marriage problem with n men and n women (complete strict preference lists).

1. **M(9) >= 420.** The instance `instances/cert_n9_420.txt` has exactly 420 stable matchings.
2. **M(11) >= 1854.** The instance `instances/cert_n11_1854.txt` has exactly 1854 stable matchings.

For comparison (public sources as of 28 and 30 November 2026): the OEIS sequence A357271 lists 330 and 1231 (the bounds of Thurber, 2002); the file of Ong, Ang, Ho, Eilers, Marks and Buzi linked from that entry gives 365 and 1690; an open pull request of the repository github.com/elder-plinius/V3R1T4S (number 936) claims 412 at n = 9. We found nothing larger.

**Not claimed.** Size 10: an instance with 1008 stable matchings (A357271 lists 1000 and says it is conjectured to be exact) was first made public by the GitHub user greedy-dog on 27 November 2026 (pull requests 1256 and 1288 of the same repository). Our search reached the same value independently, later the same day. Our instance is included only so that the value can be checked here. Sizes 13 and 14: values of an earlier draft (9604 and 20880) are superseded by 9836 and 24,992 in that repository and are withdrawn.

## How to check

Python 3. Counters A and B use the standard library only; counter C needs `numpy` and is fast only with `numba`. Run in this folder:

| Check | Command | Expected output | Time |
|---|---|---|---|
| Counter A (backtracking) | `python counters/count_backtrack.py instances/cert_n9_420.txt instances/cert_n10_1008.txt instances/cert_n11_1854.txt` | 420, 1008, 1854 | seconds |
| Counter B (written separately) | `python counters/count_second.py instances/cert_n9_420.txt instances/cert_n10_1008.txt instances/cert_n11_1854.txt` | 420, 1008, 1854 | seconds |
| Counter C (all n! matchings, no pruning) | `python counters/count_bruteforce.py instances/cert_n9_420.txt instances/cert_n10_1008.txt instances/cert_n11_1854.txt` | "all 362880 matchings tested ... 420", "all 3628800 ... 1008", "all 39916800 ... 1854" | about half a minute in all with numba |
| The OEIS-layout file, counted again | `python counters/count_oeis_format.py oeis/a357271_proposed_instances.txt` | order 9: 420, order 10: 1008, order 11: 1854 | seconds |
| The lists come from the printed words | `python tools/rebuild_from_word.py instances/cert_n9_420.txt instances/cert_n10_1008.txt instances/cert_n11_1854.txt` | three lines ending in "True"; 33 events (1 cyclic exchange) for n = 9, 43 for n = 10, 52 for n = 11 | 1 s |
| Outside control of counter A | download `a357271_1.txt` from https://oeis.org/A357271 and run `python counters/count_oeis_format.py a357271_1.txt` | 81, 365, 1690, 7123, 27059 for orders 7, 9, 11, 13, 15, as that file states | not timed |

Each counter reads the lists and uses only the definition: a man and a woman block a matching if each prefers the other to the partner the matching gives; a matching is stable if no pair blocks it. The three counters share no code.

The outside control was made here for orders 7 and 9 only (81 and 365), on a copy of those two instances; the file itself is not included in this package.

## What is not established

- Optimality. Nothing is shown about upper bounds, and different runs of the search end at different values.
- Novelty. As of 30 November 2026 we did not find larger values in public sources: OEIS A357271 and its linked file; the repository github.com/elder-plinius/V3R1T4S (record table and pull requests on this problem); the 2026 preprints of Jo, of Xiu and of Kawarabayashi, Wada and Yoneda. Thurber's values are taken from the OEIS. We have not examined in general whether a composition of known smaller instances reaches these values.
- A formal proof. The counts are computations; there is no Lean proof for sizes 9 and 11.
- The search that found the instances cannot be repeated from this folder: the search programs are not included. The statements do not depend on the search.

## How this work was carried out

The work in this paper was carried out by the author with the use of the AI system Claude (Anthropic) and his own tool, Economic Modeling Studio ("The Studio"), https://github.com/tatashbar/Economic-Modeling-Studio, under the author's direction and step-by-step guidance. The author chose the problem, directed the work at each stage, decided which results to pursue and set the standards of verification. Under that direction the AI system was used to derive and check proofs, to write the programs, to run the computations and to draft the text. The author has read the statements of the results and followed the overall structure of the proofs, but has not checked every argument line by line. The line-by-line verification was delegated to separate AI-assisted checks of the arguments, with corrections where needed. The author is responsible for the content and for any errors. The results have not yet been peer reviewed.

The views expressed are those of the author and do not necessarily represent the views of the IMF, its Executive Board, or IMF management.

## Licence

The paper, the instances and the other data and text are licensed under Creative Commons Attribution 4.0 International (CC BY 4.0). The programs in `counters/` and `tools/` are licensed under the MIT License. See `LICENSE`.

## How to cite

Atashbar, T. (2026). *Instances of the stable marriage problem with 420 stable matchings at n = 9 and 1854 at n = 11.* Version 1.1, 30 November 2026. https://doi.org/10.5281/zenodo.24670370 (all versions); https://github.com/tatashbar/stable-marriage-many-stable-matchings.

> This repository is part of the **experiments** I run in [my AI Studio](https://github.com/tatashbar/Economic-Modeling-Studio) using different AI models. I choose each problem, propose an approach, and guide the work step by step. I follow the main reasoning and decide whether to accept it, reject it, or suggest an alternative. I generally review the text and code at a high level, looking more closely when needed. So if you ask me about a specific detail later, I'll probably need to revisit it to refresh my memory. Any errors are mine. The results have not yet been peer reviewed.
