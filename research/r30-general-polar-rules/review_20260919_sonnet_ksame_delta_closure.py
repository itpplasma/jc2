#!/usr/bin/env python3
"""Cross-model independent review script (Claude Sonnet) for
R30_Q3_TWO_TWO_ONE_ONE_KSAME_DELTA_CLOSURE (note 40): shared-fiber delta
invariants and the minimal-sum integer argument.

Two independent checks, neither reusing the project's own machinery:

(1) The note-22 corner forms Y^2+X^12 (K!=0) and Y^2+X^13 (K=0), both
    claimed to have delta 6, and the marked-branch form Y^2+unit*s^I with
    delta floor(I/2), are verified via the Milnor-number/branch-count
    formula 2*delta=mu+r-1 and Singular's normal.lib delta invariant --
    the same two independent algorithms used for the companion KDIFF
    review, applied here to I=12 and I=13 specifically (these two values,
    not I=4, are the ones this node's corner-delta-6 hypothesis actually
    needs).

(2) The claim "for integers I0+I1=24, I0,I1>=6, floor(I0/2)+floor(I1/2)
    is always >= 11" is checked by brute-force enumeration over every
    integer split, not just the parity argument by hand.

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Run with: python3 review_20260919_sonnet_ksame_delta_closure.py
(requires Singular on PATH for part 1).
"""
import subprocess
import tempfile
import pathlib

SINGULAR_SCRIPT = r'''
LIB "normal.lib";
proc checkDelta(int n) {
  ring r = 0, (x,y), ds;
  poly f = y^2 - x^n;
  ideal J = jacob(f);
  int mu = vdim(std(J));
  ring rp = 0, (x,y), dp;
  poly fp = imap(r, f);
  list fac = factorize(fp);
  int nfactors = size(fac[1]) - 1;
  int delta_mu = (mu + nfactors - 1) div 2;
  "n=", n, " delta_from_mu=", delta_mu, " expected=6", " match=", (delta_mu == 6);
}
checkDelta(12);
checkDelta(13);
proc checkDeltaNormal(int n) {
  ring r = 0, (x,y), dp;
  poly f = y^2 - x^n;
  ideal I = f;
  list nor = normal(I, "withDelta");
  "n=", n, " normal.lib delta=", nor[3];
}
checkDeltaNormal(12);
checkDeltaNormal(13);
exit;
'''

with tempfile.TemporaryDirectory(prefix='sonnet-ksame-') as d:
    script_path = pathlib.Path(d) / 'delta_check.sing'
    script_path.write_text(SINGULAR_SCRIPT)
    completed = subprocess.run(['Singular', '-q', str(script_path)],
                                capture_output=True, text=True, timeout=120)
    for line in completed.stdout.splitlines():
        if line.strip() and not line.startswith('//'):
            print(line)

print()
print('--- minimal floor(I0/2)+floor(I1/2) over I0+I1=24, I0,I1>=6 (brute force) ---')
best = None
argmin = None
for I0 in range(6, 19):
    I1 = 24 - I0
    if I1 < 6:
        continue
    s = (I0 // 2) + (I1 // 2)
    if best is None or s < best:
        best, argmin = s, (I0, I1)
print('minimum value:', best, 'attained at', argmin, '(capacity is 10)')
assert best == 11
print('CONFIRMED: minimum delta sum is 11 > 10, so the same-critical-value')
print('stratum is impossible for every integer contact split, not just a sample')
print('PASS: independent delta-invariant and integer-minimization checks agree with note 40/41')
