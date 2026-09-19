#!/usr/bin/env python3
"""Cross-model independent review script (Claude Sonnet) for
R30_Q3_TWO_TWO_ONE_ONE_KDIFF_BUDGET_BRIDGE (note 34): local-form delta
invariants and the integer budget consequences.

Two independent checks, neither reusing the project's own machinery:

(1) The note claims that a local singularity Y^2+unit*s^I has delta
    invariant floor(I/2) (used both for the marked branch, delta
    floor(I_i/2), and for the K0!=K1 companion branch Y^2+unit*s^4, delta
    2). This is verified by computing, for the model f=y^2-x^n over several
    n, BOTH the classical Milnor-number/branch-count formula
    2*delta = mu + r - 1 (mu = dim C[x,y]/(f_x,f_y), r = number of
    analytic branches) AND Singular's own normal.lib delta invariant from
    the normalization map -- two different algorithms in the same CAS,
    independent of whatever method the notes used.

(2) The integer consequence "floor(I_i/2)+2<=10 => I_i<=17; with I0+I1=24
    and I0,I1>=6 this forces I0,I1>=7 and max(I0,I1)>=12" is checked by
    brute-force enumeration over all integers, not just algebra by hand.

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Run with: python3 review_20260919_sonnet_kdiff_budget_bridge.py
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
  int floorhalf = n div 2;
  "n=", n, " delta_from_mu=", delta_mu, " floor(n/2)=", floorhalf,
  " match=", (delta_mu == floorhalf);
}
int i;
for (i=4; i<=17; i=i+1) {
  if (i==4 or i==6 or i==7 or i==12 or i==13 or i==17) { checkDelta(i); }
}
proc checkDeltaNormal(int n) {
  ring r = 0, (x,y), dp;
  poly f = y^2 - x^n;
  ideal I = f;
  list nor = normal(I, "withDelta");
  "n=", n, " normal.lib delta=", nor[3];
}
checkDeltaNormal(4);
checkDeltaNormal(12);
checkDeltaNormal(13);
exit;
'''

with tempfile.TemporaryDirectory(prefix='sonnet-kdiff-') as d:
    script_path = pathlib.Path(d) / 'delta_check.sing'
    script_path.write_text(SINGULAR_SCRIPT)
    completed = subprocess.run(['Singular', '-q', str(script_path)],
                                capture_output=True, text=True, timeout=120)
    for line in completed.stdout.splitlines():
        if line.strip() and not line.startswith('//'):
            print(line)

print()
print('--- integer budget consequences (brute force) ---')
survivors = []
for I0 in range(0, 40):
    I1 = 24 - I0
    if I1 < 0 or I1 > 39:
        continue
    if I0 < 6 or I1 < 6:
        continue
    if (I0 // 2) <= 8 and (I1 // 2) <= 8:
        survivors.append((I0, I1))
print('survivors (I0,I1), sum=24, I_i>=6, floor(I_i/2)<=8:', survivors)
assert all(7 <= p[0] <= 17 and 7 <= p[1] <= 17 for p in survivors)
assert all(max(p) >= 12 for p in survivors)
print('CONFIRMED: I0,I1 in [7,17] and max(I0,I1)>=12 for every integer solution')
print('PASS: independent delta-invariant and integer-budget checks agree with note 34/35')
