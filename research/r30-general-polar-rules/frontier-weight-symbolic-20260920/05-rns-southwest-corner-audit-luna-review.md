# Independent Luna Max review: RNS southwest-corner audit

Reviewed against main@e2f41c3b3e21fd802948df3ab54e7889878e68c6.

Status: INDEPENDENT-PASS-WITH-SCOPE after an encoding-only repair.

The mathematical falsifier is correct:
H=x y^2, U=x, V=y+x^2 y^4, with
J(U,V)=1+4 x^2 y^3 and H D_H(2x)=-4 x^2 y^3.
Thus the uncoupled quotient/image equation holds while the predicted
southwest coefficient vanishes. The A=y(1+xy) example correctly refutes
blanket polynomial monomialization. The genuine RNS coupling remains
untested.

Pre-repair note SHA256:
f263d84d98d52f73f556918d755858e231067eb626db15e99ddf20e66e9bc5fa

Post-repair note SHA256:
4681ffd24acd0cc2c4bc8fb6af61678c464a7681883df4d54cdda86311afe17d

The repair removed five ASCII backspace bytes and restored the mathematical
notation in a plain-text-safe form. First unsupported bridge: support and
resonance data without the coupled Hamiltonian relation do not imply a
nonzero southwest corner or a universal RNS exclusion.
