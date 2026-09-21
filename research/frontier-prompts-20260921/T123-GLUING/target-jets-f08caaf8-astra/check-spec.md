# Mathematical checker specification and limits

Status: author controls only. The universal claims, including all exceptional
cases, are proved on paper in proof.md and capacity-boundary.md.

J18 specification: for u=t^4(1+a t+b t^2+c t^3), set
v=t^8+2a t^9+(a^2+2b)t^10+(2c+2ab)t^11. Use tau=t*phi(t)^(1/4).
Compute the coefficients of tau^13, tau^14, tau^15, tau^17 by exact rational
coefficient extraction. Check the displayed eliminations, including a=0,
b=3 after scaling a=1, the exceptional (-12/5,-8/5), and the even/nonprimitive
stratum. Independently check u=t^4(1+a t), v=t^12+3a t^13 for (5,13).
The actual polynomial family u=t^4+t^b, v=t^8+2t^(b+4) supplies a boundary
control b=7 and a falsifier b>=9 odd of the stronger delayed-jet shortcut.

Boundary specification: with L=p+q, inherited orders dividing p or q,
pairwise-coprime genuine orders, at most two total genuine orders, and
actual cap A<=L-1, verify J=M-c+pq*D0-L(c+1)>=0 and strictness outside
(2,3). The first algorithm solves the six exact cap-count formulas. For
added A it uses the least positive H with HL=1 modulo A; the least
index e=(HL-1)/A must be integral, >=2 and >H when H>1. Other allowable
indices increase by multiples of L and therefore only increase J.
The second algorithm instead evaluates the integer signed equation

    abs(Q*(2-t-u-2v)+sum_old Q/B-sum_added Q/A)=L

for each raw v. It does not import or use the first six v formulas.
The v=0 two-added-cone case is checked using actual integral residues,
not fractional lower bounds substituted as ramification indices.

Explicit mutations: wrong coefficient at the exceptional J18 root;
allowing second exponent17; omitting the first-pair nonzero coefficient;
nonintegral cap count; inherited cone order dividing neither p nor q;
fractional tail index; and removing T>=1 from the arithmetic implication.
The last case is preserved as a scalar countercontrol, not a source.

The checkers do not verify the geometric source-to-cap construction, the
same-normalization marking, source branch separation, or existence of a
Keller source for a numerical record. They do not classify arbitrary
Puiseux germs. In particular a passing table cannot promote an unreviewed
geometric ancestor or any unrestricted JC2 claim.
