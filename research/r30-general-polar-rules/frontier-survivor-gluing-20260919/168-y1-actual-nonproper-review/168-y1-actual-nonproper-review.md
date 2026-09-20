# Luna review: actual nonproper Y1 source record

20 September 2026. **PASS WITH SCOPE.** Independent Luna Max repair review of
the literal control

\[
F(x,y)=(U,V)=(x,y+xy^2).
\]

The final exact replay returns
`PASS_EXACT_ACTUAL_NONPROPER_SOURCE_RECORD_WITH_SCOPE` at the packet's frozen
source base `400859db`.

## Verified claims

The review reconstructs and checks:

* \(J(F)=1+2xy\ne1\), so the source is deliberately non-Keller;
* \(W=xy\) and the smooth finite normalization
  \(N=\mathbf C[U,V,W]/(W^2+W-UV)\);
* the two \(U=0\) branches \(R=(U,W)\) and \(E=(U,W+1)\), with \(R\)
  retained and \(E\) missing;
* the source identification \(X\simeq Y\setminus E\) on the \(U\ne0\) and
  \(W+1\ne0\) charts;
* the target branch equation \(B=1+4UV\) and
  \(F^*B=(1+2xy)^2\);
* complement coordinates \(T=4UV\), \(t=2xy\), and
  \(T=t(t+2)\), giving a degree-two finite étale cover;
* \(\Gamma=\mathbf Z^2\), \(H=\langle a,b^2\rangle\), sheet action
  \(a\mapsto1\), \(b\mapsto(12)\), and
  \(H_{\mathrm{fill}}=1\) after both retained meridians are filled;
* trace, different, and discriminant identities;
* the repaired coordinate-trace calculation: with the conjugate root
  \(W'=-W-1\), the checker computes
  \(\operatorname{Tr}(x)=U+U=2U\) and
  \(\operatorname{Tr}(y)=W/U+W'/U=-1/U\). The latter has valuation \(-1\)
  along the target line \(U=0\), so the stated simple-pole control is exact;
  it is not a regularity or Keller theorem; and
* the complement \(H^2\) class together with its death after filling.

Both source-provenance mutation tests are rejected. The packet is therefore a
source-faithful actual-plane control, not the earlier synthetic common-record
fixture. The first draft of the trace patch used self-comparison assertions;
the reviewed checker version repairs that defect by explicitly summing the two
conjugate roots. An independent multiplication-matrix check in the basis
\(1,W\), using \(W^2=UV-W\), reproduces both coordinate traces and the simple
pole.

## First unsupported bridge

\[
\text{actual hypothetical Keller source}
\Longrightarrow
\text{source-labelled record with a surviving filling quotient or a
nonbounding global obstruction}.
\]

The missing divisor alone does not force a nontrivial filling quotient in this
control. No Keller conclusion or JC2 result follows.

## Frozen hashes

* note: `98093bf84cbc6346666afa4e1405f9acd9fd269246185987c377af7e662efb99`
* checker: `607fde940b2f549027d2e38a32a0003de218f0f957be74c34e4f8fb100c343f1`
* record: `0e22f603a87985982ccc17742d83916298fc0aaf891f8f44e2ebe980222a9ff2`
* receipt: `6e3a15609f1ef37fd93697764cba50bd099c624da9850f29191ecd8722ddbf0a`
