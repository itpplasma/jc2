#!/usr/bin/env python3
"""Independent review oracle for
  research/general-pq-carry-20260911/finite-moment-coordinates-all-m.md
  research/general-pq-carry-20260911/m3-weighted-collapse-and-pole-endgame.md
(JC2, chris@716b838 / e1f477a).

Nothing is imported from the repository or from the notes' own checkers; the
parametrization formulas were retyped from the notes.  Each part prints its own
exact-check count; this driver runs them all and prints the total.

  part 1  oracle_part1_expansions.py    F^(4/3), F^(5/3) expansions, weights
  part 2  oracle_part2_faces.py         the section-3 weight table from the
                                        FULL 57-parameter form
  part 3  oracle_part3_fast.py          cube-face lemma, wt(G)=nD, first
                                        exposed Newton edge -> deg_r F = 3
  part 4  oracle_part4_fast.py          note 1 (all-m moments, triple root),
                                        note 2 section 4 (completion, (7),
                                        no-gap lemma, pole cases)
  part 5  oracle_part5_n4endgame.py     tied-pole identities, section 5 endgame
  part 5b oracle_part5b_n4_system.py    the (3,4) collapsed system decided by
                                        Groebner bases, built from scratch
  part 6  oracle_part6_controls.py      hostile controls
  part 7  oracle_part7_fast.py          the upstream W(0)!=0 scalar identity
  part 7b oracle_part7b_E.py            t_1(0) = -(2/81) E, i.e. which
                                        numerator equation really forces E=0
  part 8  oracle_part8_endtoend.py      a concrete (A,B,C) at (3,2): the real
                                        J(F,G) really has the predicted
                                        weight-25 obstruction, and loses it on
                                        the triple-root degeneration
  part 9  oracle_part9_n5_endtoend.py   the same for the n=5 lemma of section
                                        3b (weight-34 obstruction)
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = [
    ("part 1  expansions and weights", "oracle_part1_expansions.py"),
    ("part 2  section-3 weight table", "oracle_part2_faces.py"),
    ("part 3  cube-face lemma and Newton edge", "oracle_part3_fast.py"),
    ("part 4  note 1 moments, triple root, section 4", "oracle_part4_fast.py"),
    ("part 5  tied poles and the n=4 endgame identities",
     "oracle_part5_n4endgame.py"),
    ("part 5b the (3,4) collapsed system by Groebner",
     "oracle_part5b_n4_system.py"),
    ("part 6  hostile controls", "oracle_part6_controls.py"),
    ("part 7  the upstream W(0)!=0 scalar identity", "oracle_part7_fast.py"),
    ("part 7b the equation that forces E=0", "oracle_part7b_E.py"),
    ("part 8  end-to-end test of the section-2 (n=4) lemma",
     "oracle_part8_endtoend.py"),
    ("part 9  end-to-end test of the section-3b (n=5) lemma",
     "oracle_part9_n5_endtoend.py"),
]
PAT = re.compile(r"(?:PART [0-9a-b]+ CHECKS|PART \d+ CHECKS):\s*(\d+)")

def main():
    only = sys.argv[1:]
    total, failed = 0, []
    for label, script in PARTS:
        if only and not any(o in script for o in only):
            continue
        print(f"--- {label}  [{script}]", flush=True)
        p = subprocess.run([sys.executable, "-B", "-u",
                            os.path.join(HERE, script)],
                           capture_output=True, text=True)
        tail = (p.stdout or "").strip().splitlines()
        for line in tail:
            print("    " + line)
        if p.returncode != 0:
            failed.append(script)
            print("    STDERR:", (p.stderr or "").strip()[-2000:])
            continue
        m = None
        for line in reversed(tail):
            m = PAT.search(line)
            if m:
                break
        if m:
            total += int(m.group(1))
        else:
            failed.append(script + " (no check count)")
    print()
    print(f"TOTAL INDEPENDENT EXACT CHECKS: {total}")
    if failed:
        print("FAILED PARTS:", failed)
        return 1
    print("ALL PARTS PASSED.  No invalid step found in either note at the "
          "scopes listed in review.md.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
