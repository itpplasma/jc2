# Commuting unit-divergence fields: exact scalar reduction and coordinate countercontrol

2 October 2026. Exact narrowing and compliant coordinate countercontrol.
The multiple-common-zero question remains open here. No completeness assumed,
no shared state changed, no promotion; controller independent review pending.

## Frozen literal source

HEAD/base `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`; full tracked
`git diff --binary HEAD` is empty, SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Initial complete untracked-input hashes are appended. Scratch manifest SHA-256
`a37aadcbd78ecaa5435b688da8004cd3ebfb0d5fb9663c40dd31e554f1499360`.
Read mathematical contract SHA-256
`9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.

Let A,B be polynomial fields on ALL C^2, [A,B]=0, div A=div B=1,
D=det(A,B) not identically zero. Their COMPLETE common zero set is finite
nonempty. At EVERY common zero, one shared local tangent frame gives
DA=diag(1,0), DB=diag(0,1). Individual zero sets are not assumed finite.
This task does NOT additionally assume a rational first integral for generic
rA+sB; the control below is not an all-positive rationally-integrable falsifier.

## 1. Exact scalar equivalence and closed duals

Commutation and determinant differentiation give A(D)=D and B(D)=D.
With Omega=dx wedge dy, direct evaluation on the generic basis A,B gives

    i_(A-B) Omega=dD,     A-B=H_D=(D_y,-D_x).

Conversely any polynomial D and A with div A=1 and A(D)=D give
B=A-H_D with div B=1, det(A,B)=D and [A,B]=0. Indeed
[A,H_D]=H_(A(D))-(div A)H_D=0. This is an exact equivalence, not a
completeness or coordinate-existence theorem.

On U={D!=0} define alpha(A)=1, alpha(B)=0 and beta(A)=0,beta(B)=1.
If A=(a1,a2),B=(b1,b2), these ACTUAL rational forms are

    alpha=(b2 dx-b1 dy)/D, beta=(-a2 dx+a1 dy)/D.

The bracket equation implies d alpha=d beta=0; their sum is dD/D.
No determinant component or pole is deleted from the global statement.

## 2. Complete individual zero divisors and common-node markings

At a common zero put C=A+B. Its derivative is the identity; its formal
linearization has no nonlinear resonance. In linearizing coordinates u,v,
C=u partial_u+v partial_v. Commutation with C forces A,B homogeneous
linear, hence A=u partial_u,B=v partial_v by their given derivatives.
The transformed volume density rho satisfies C(rho)=0, since div C=2;
positive weights force rho constant. Thus D is a nonzero constant times
uv locally, alpha=du/u,beta=dv/v. This formal argument already proves
local dimensions, simple branches, transversality and the indicated residues.

An isolated zero of A would be preserved by the local flow of commuting B,
so B would vanish there. But at every common zero A's zero set is a curve,
contradiction. Thus A has no isolated zero; similarly B. Write A=f A0,
where f is the gcd of its coefficients. From

    1=div A=f div A0+A0(f)

one obtains: f is squarefree; its components are smooth and pairwise disjoint;
A0 has no zero on f=0. A0 also has no zero off f=0, because any such zero
would be an isolated A-zero after the gcd removal. Hence A0 is nowhere zero,
and Z(A) is precisely the reduced smooth divisor f=0. The same argument
gives B=g B0 with B0 nowhere zero and Z(B) the reduced smooth divisor g=0.
Every common zero is a transverse intersection f=g=0; f,g share no component.

Consequently D=f g h for polynomial h=det(A0,B0), and h is nonzero at
every common zero. ALL extra h components must still be retained. Neither
f,g nor h is claimed to be a polynomial coordinate, a unit, or a Keller pair.

## 3. Residues and the surviving exact term

Factor D=k product_i f_i^(m_i). Invariance gives polynomial cofactors
A(f_i)=p_i f_i,B(f_i)=q_i f_i and exact identities
sum_i m_i p_i=sum_i m_i q_i=1. Closure makes each divisorial residue of
alpha constant on the normalization of its global irreducible f_i.
At each common node its two branches have alpha residues 1 and 0. They
therefore belong to TWO DISTINCT global D components, each multiplicity 1.
They are respectively components of Z(A) and Z(B), not a self-node of
one irreducible determinant component. Extra D components remain unconstrained
by these node markings and must not be silently merged with these divisors.

Algebraic partial-fraction reduction of a closed rational one-form on C^2
subtracts its higher polar parts as an exact rational differential; closure
forces the remaining simple-pole residues constant. Subtracting those logarithms
leaves an exact rational form. Thus, retaining ALL components, one may write

    alpha=dF+sum_i lambda_i df_i/f_i,
    beta=-dF+sum_i (m_i-lambda_i) df_i/f_i,

with rational F whose polar divisors, if any, lie in D=0. It is regular
near every common node; it need not be constant. Even absence of higher poles
or a polynomial F does not remove this term, as the exact control proves.

## 4. Fully compliant coordinate countercontrol

On the entire polynomial plane set D=xy and

    A=x(1-xy)partial_x+xy^2 partial_y,
    B=-x^2y partial_x+y(1+xy)partial_y.

Direct identities: div A=div B=1; A(D)=B(D)=D;
A-B=x partial_x-y partial_y=H_D, so [A,B]=0 and det(A,B)=D.
Individual zero divisors are Z(A)={x=0}, Z(B)={y=0}; their COMPLETE common
zero set is {(0,0)}, with the requested two derivative matrices. The duals are

    alpha=dlog x+d(xy), beta=dlog y-d(xy).

For nonzero r,s, rA+sB has only the origin as zero, with spectrum r,s:
off xy=0, simultaneous vanishing would require r-(r+s)xy=0 and
s+(r+s)xy=0, whose sum is r+s; if r+s=0 those equations require r=0.
On each retained axis its nonzero eigenweight rules out additional zeros.
No rational first integral of these combinations is asserted.

There is NO nonzero rational P of joint weight (1,0): A(P)=P,B(P)=0
would imply (A-B)(P)=P. In birational coordinates (x,D), the latter field
is x partial_x, so every rational solution is P=x h(D), h in C(D).
Then B(P)=xD(h'-h), forcing h'=h. A rational h with a finite pole cannot
satisfy this because differentiation raises its pole order; a polynomial h
cannot satisfy it either by degree. Thus h=0. In particular there is no
polynomial Keller eigen-coordinate pair. More generally a rational joint
eigenfunction of weights (a,b) has the form x^n h(D), n=a-b in Z, and
h'/h=n+b/D. The logarithmic derivative of a rational h tends to zero at
infinity, forcing n=0; then h is a constant times D^b with b in Z. All
rational joint characters have equal weights, a rank-one character group;
there are no rational two-torus eigen-coordinates after a character-basis change.

The entire volume-preserving automorphism X=x exp(xy), Y=y exp(-xy)
conjugates A,B to X partial_X,Y partial_Y; its inverse is
x=X exp(-XY),y=Y exp(XY). Thus this control is complete and admits an
analytic torus action, but its required coordinates are not rational.
It refutes the coordinate implication, not completeness or common-zero uniqueness.

## 5. Precise block and surviving suffix

The joint hypotheses give the scalar Liouville equation, complete smooth zero
divisors, closed duals and fixed node residues. They do not annihilate the
rational exact term F or create polynomial joint eigen-coordinates. Any route
using that implication has its first invalid bridge here, with the entire-plane
control above. Additional actual-source rational integrability/eigenpair data
would need their own adapter; they cannot be dropped and silently recovered.

The remaining multiple-zero question is whether a polynomial div-1 field A
with A(D)=D can have several common zeros with H_D, all of the prescribed
joint type. This packet neither rules that out nor constructs it. If an
actual source separately supplies Keller coordinates, the existing inverse
and zero-count consumers survive; this control supplies no Keller source.

## Complete initial untracked-input hashes

```
c73112de459d3e6a5dca2ff6680fdf4bc4baeef190ad252efbce18ef604a0d51  research/jobs/B0/joint-factor-divisors/normalization-cross/luna-review-campaign-20261002.md
ed8ab86e2781696f72988da0477cc1a72762d266f4689166f4c999aef17a9c94  research/jobs/B0/joint-factor-divisors/pole-cross/campaign-20261002/review.md
6f0e4a8f175626506e4cac888ae2a62c9946727e21a2d881795ed6cfd7159fe1  research/jobs/B0/joint-factor-divisors/residue-cross/campaign-20261002/luna-review.md
bb0d09131549580c25bf69c035a93de9638a30845d1c25b381e368f653af93af  research/jobs/B0/nonlinear-sign-mechanisms/degree-tradeoff/luna-review-20261001.md
d5dbae0d6a50599a4ee1cf0a144a504ede5d7e13531b61fba13af577fa9b38d1  research/jobs/B0/nonlinear-sign-mechanisms/intersection-lattice/campaign-20261002/independent-review.md
ad483beb55f1524a2e40147131684572a07aa7946139c6b64f901f959c7fa9b5  research/jobs/B0/nonlinear-sign-mechanisms/nonlinear-eliminate/luna-review-20261001.md
bfef4b90618ea8abeb4693a149cadecd4a217e61f18acbd0344ef09a844816f7  research/jobs/B0/nonlinear-sign-mechanisms/sign-countercontrol/campaign-20261002/luna-review-delta.md
bf32f19c99c3b14c38e1f97700c3fd0739fcb55763f9c9fa41f3c004ea69bd68  research/jobs/B0/sol-global-adversarial-20261002/sol-20261002-cont-birational-review.md
f8acaae4d256ae9f606596697a276734f364488f967c26292835e029259e1142  research/jobs/B0/sol-global-adversarial-20261002/sol-20261002-cont-positive-birational.md
10ad0e9cb4ca6fcd513059d98078adc07e2ea864fb18d1e558f9f524d620f4f6  research/jobs/B0/sol-global-adversarial-20261002/sol-20261002-cont-positive-classification.md
89b0cd0753f97f336a22db6c2cb607a192944e7963043076d02487940f28ced2  research/jobs/B0/sol-global-adversarial-20261002/sol-20261002-cont-positive-triangular-review.md
32ee6ffaca3b47eb322ce4c0a97ac9589a002f4832f1e0e8ae4f6f441af4a225  research/jobs/B0/sol-global-adversarial-20261002/sol-20261002-cont-primitive-independent-review.md
9606ca5cc11f250fb6315c5b04db2adb83bb1e91ac849cb7e2da7d411b294b9e  research/jobs/B0/sol-global-adversarial-20261002/sol-20261002-cubic-audit.md
c4c4ac404aceccc3b5352bddbf63a2947169782cc911e40dc4a9faea5b0948c6  research/jobs/B0/sol-global-adversarial-20261002/sol-20261002-family-control.md
e9d9219baf3ab2b0a78b7c7069f1cd42ba6cc6f555032bc828bff421d89545cc  research/jobs/B0/sol-global-adversarial-20261002/sol-20261002-full-pencil-control.md
93a14a404e553c416ae1f628e75d5c349f28ff8fc09ec578dd539aa722fc3bc8  research/jobs/B0/sol-global-adversarial-20261002/sol-20261002-kummer-control.md
6bcdcff25e0be2715a9ce3d926961e2dbd41f741dd06f3ecd3527e6b18fb3102  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-allocation.md
52691ec1677bdd111395b6e105688003eb45508e33dbff7fc916ae5b42dba521  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-boundary.md
40a4f42819ef699fa689068997e996295366a65c9e6fd638145a3687618fc181  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-controls.md
45d96dcc4207f28486077124187b646f0c648b0b930d97c9e9e8b0b9c280f6b5  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-freeze.json
3bca4951200d5d3a914309a70c089a1194c90b91765de78709680e2fc3f5794f  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-independent-review.md
1360ca8cf5b177e601e1826c55e69fcaada30b4be513d0cb49d6b1cb37479481  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-logforms.md
1161ab1e903302adfc9006dc9dbce57ad8e0570fe78e54d7d89d806d75833d0a  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-multiple-start-freeze.json
d1a027cbb69d957fac3e5ea5a95714918c4a4916de1218f249c5c52718b38121  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-positive-divisor.md
fa9d77ea85fc228208f2c432c69dbae254f7cd80a15409eea660922b1451640a  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-positive-graph.md
5a4723bc4458f03961fb966f20f45207d0781070249a51116564a60165aba9d9  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-positive-output-freeze.json
df8a6131beafe4e78c74631a5c3c4de62af7f39df84f4c2643b6a50bec73387c  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-positive-start-freeze.json
3bf271dcd66713719d668b238bbb16fb95c50a9d4db023776dae5f97b2e496ed  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-positive-synthesis.md
a2188fa0631093d14a88bb925b2dc99981ed49b07533e32144616e3098fbae49  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-synthesis.md
870fb63504b3adc30a9a8905240bafb246f31bfe79d437efc5272d58fef9e137  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-topology.md
70fc90593d177e8e586cf0c28701d3d5e1dfe7aaf92f8156f600e7fe6fa13347  research/jobs/B0/sol-global-boundary-20261002/sol-20261002-units.md
8482617ecde86eb5e5dc6ef626eef57c4dd0e5c8d386c1c4957bf01d828be6b0  research/jobs/B0/sol-global-critical-20261002/sol-20261002-critical-scheme.md
6a5cb2fe38a8781f1a8d527b92fb91808d58625c87ed52d98709222ab3242421  research/jobs/B0/sol-global-critical-20261002/sol-20261002-cusp-falsifier.md
d1e7af07b3585fdd31bf1ee2d979066b73dab5366dd104580d6114615ff71250  research/jobs/B0/sol-global-critical-20261002/sol-20261002-euler-continuation-synthesis.md
9371db876a39336c9358ae72a4c65439623bd03e6eeae884769b3842b7cd39bc  research/jobs/B0/sol-global-critical-20261002/sol-20261002-euler-global-repeat-continuation.md
1aa6e737f460425c2cf8e0d1e3cb1f404d6fe9ad0d839a38f971a2a9a5c15507  research/jobs/B0/sol-global-critical-20261002/sol-20261002-euler-local-repeat-continuation.md
53671855139e41b56d97f1e354772c6bb6986964226c8aab211a22f7563f4cc3  research/jobs/B0/sol-global-critical-20261002/sol-20261002-euler-triangular-independent-review.md
4b6dd17f0f6f6452aa476e6e2c3c368558c4ab64e344fd9a4af00bce0a2fb0bb  research/jobs/B0/sol-global-critical-20261002/sol-20261002-family-braid.md
dab8430ed2b76622dcf83b81303678ba24ae60e116d03226849ccb7583c96593  research/jobs/B0/sol-global-critical-20261002/sol-20261002-gradient-elimination.md
93a1830cdebf32386dcca3d7d755354df7539da69ffb658d0c1f818d3d152539  research/jobs/B0/sol-global-critical-20261002/sol-20261002-independent-audit.md
772b302167e02afbe37b3611e3d7800513b0cc418f62a9f723e00d0973c51c7e  research/jobs/B0/sol-global-critical-20261002/sol-20261002-lead-synthesis.md
053a5bbc558e75901c028158f85d709dfaada88debdefc3988b42eacf6af5c9f  research/jobs/B0/sol-global-critical-20261002/sol-20261002-monodromy.md
2b0e79bc8f16b79dcdd960bffae948e3c4e88d7b4758143ce5b7fb6fe117c70e  research/jobs/B0/sol-global-critical-20261002/sol-20261002-newton-infinity.md
677fc47d0504775a74f9750a180de93b18c5b9079dc2c1b6f318837c87892256  research/jobs/B0/sol-global-descent-20261002/differential-termination.md
3e03a738a7bc44de83014c4855a8215bf76a6d9fdf430145bc5d09ce696bd02d  research/jobs/B0/sol-global-descent-20261002/key-semigroup.md
6783a79401e8c91c071c6d83445f8876e1654d0d3ae8f152f59747fe897e756a  research/jobs/B0/sol-global-descent-20261002/legal-descent.md
3e22c72aedc2a206dc029a0cb01c060215256b090ff3b1d64ce9238b6d088229  research/jobs/B0/sol-global-descent-20261002/review-input.patch
2891182b535765a38c1a1e7f0d646c2d1f87ee73b3946bc4f78d3749d4837458  research/jobs/B0/sol-global-descent-20261002/sol-20261002-n1-admission.md
745a48b608b4a42c488fbce127ed66633a73a9c69ac285f979818a9072114829  research/jobs/B0/sol-global-descent-20261002/sol-20261002-opposite-corner.md
471223e42ab4e3dc01f02ffdcbaee01a7c04e161bbbf6bcef70986e012477632  research/jobs/B0/sol-global-descent-20261002/three-generator.md
6b8979f634c535c29164ad1e37fd8b11f73178fe0d9312eae06da3b7c68fa2b5  research/jobs/B0/sol-global-dmodule-20261002/sol-20261002-completion.json
4089f087ebab2d21ff2abdccbe2a9d47b96e70076c65b81c6df8bc5b13ebc3ee  research/jobs/B0/sol-global-dmodule-20261002/sol-20261002-review-freeze.json
4801ed02c9913ecbc068aeb05d4649b8d32ac4e59c3a798cef9dce17afe31a7f  research/jobs/B0/sol-global-dmodule-20261002/sol-20261002-synthesis.md
d3075c1b055e0c01ad8e40c43277b056326184d3703e9061681c4d6d30286ca9  research/jobs/B0/sol-global-dmodule-20261002/sol-flow-20261002-control-review.md
ffc2d0adb390e5913416e6ac105f44138497c1c7095fb7f2a34f92eb1ab32efc  research/jobs/B0/sol-global-dmodule-20261002/sol-flow-20261002-control.md
382257abb7670ea23bbf13466fa4f4e0e99034fdebcf88589e7ce2eb74fbf4d8  research/jobs/B0/sol-global-dmodule-20261002/sol-flow-20261002-freeze.json
335db26e103f990241d0aea5f2082c31fc17fbdd762e50af92fec262a4062274  research/jobs/B0/sol-global-dmodule-20261002/sol-flow-20261002-reviewB.md
b12b9e94f9b78f29a66133106f1ff7641e8d7c6d54c7503a3a19a5f6dc0f1663  research/jobs/B0/sol-global-dmodule-20261002/sol-flow-20261002-synthesis.md
f35a795f88372f0cfc223570a6e4dfc2172d6e614653183417981c7ae267d9f2  research/jobs/B0/sol-global-dmodule-20261002/sol-flow-20261002-workerA.md
ebbf68c252b2e48db0d1d7a37e6f9e4282791c825864812e095690b6f5452095  research/jobs/B0/sol-global-dmodule-20261002/sol-flow-20261002-workerB.md
924681079788886c85549b0a082d7d48c3d51394fedc16f0abfee97a6b338bcd  research/jobs/B0/sol-global-dmodule-20261002/worker1.md
0d477d9956ddf683b8618fb6189648b0ee0b5a3078ed9003d19085a75e999c8e  research/jobs/B0/sol-global-dmodule-20261002/worker2.md
52c3b48a37d174c4b5482332a6e8772352803c42595901e8d4c78851179028d2  research/jobs/B0/sol-global-dmodule-20261002/worker3.md
343bb55840ae429fd903cfc0581ceaa29cb0448eb80cbaa086b91111a379ffe2  research/jobs/B0/sol-global-dmodule-20261002/worker4.md
d31659d8b05820750b2dfe02bd5a79f1995179fb010084e6a0b721e5273891c9  research/jobs/B0/sol-global-dmodule-20261002/worker5.md
d5af03a29d04ad17fa064d175d63336bf4bf464fafe69aed76705552c62f59b6  research/jobs/B0/sol-global-dmodule-20261002/worker6.md
4e90d32c54c236be25feec602137dd748ddc007e1860dcae610c158e29fa3d27  research/jobs/B0/sol-global-dmodule-20261002/worker7.md
89d36bd47c6d7ef4171a5310bb9a9d35a429ab63bf2910081ca5da3397f55f16  research/jobs/B0/sol-global-euler-family-20261002/sol-20261002-affine.md
91c8af681889ea6af7d5951743078e51bbf72347f467b4666da12dc71ba93cda  research/jobs/B0/sol-global-euler-family-20261002/sol-20261002-completeness-review.md
6c26d55a4d730f5f7e7de289a3a7a2504a658b20125a7fbf148ba462b31aa4ed  research/jobs/B0/sol-global-euler-family-20261002/sol-20261002-completeness.md
8ea03be0f64f120d073b9c280fe89dce6ec7f38eaaa927b3edb9da4b75100375  research/jobs/B0/sol-global-euler-family-20261002/sol-20261002-corner-algebra.md
ee3d73c4743d89565df928182912cd578b03c99af221fa2c863204f9640b71f9  research/jobs/B0/sol-global-euler-family-20261002/sol-20261002-family-control.md
e572069c02e6cd6530a317c45a9f2a6966c2d1f14ddcec215850cac3af2e7034  research/jobs/B0/sol-global-euler-family-20261002/sol-20261002-moving-residue.md
785dd83d959ec6907459722ea61ab1211cb8c284ebe3ff33d0c20f787b1b4de7  research/jobs/B0/sol-global-euler-family-20261002/sol-20261002-synthesis.md
ad08f65fea5bdda4ec9970b116a88285875b0a194473b331a6bdb1fa33b22490  research/jobs/B0/sol-global-euler-family-20261002/sol-20261002-zero-scheme.md
0019a442f9b86eab6aff2f4dda5b2abfd345a302e0de48d79a4dac9b2bfdbaff  research/jobs/B0/sol-global-pencil-20261002/sol-continuation-saturation-falsifier.md
1b6e1e878578be9f56430ba5830d1b67e30cd39f3816ee96ab4c020e41d0f747  research/jobs/B0/sol-global-pencil-20261002/sol-continuation-saturation-freeze.json
8513453d78035bcdfd51fae060b5e8ca54e0bb379cb4fdc002cd73bba0bb7574  research/jobs/B0/sol-global-pencil-20261002/sol-continuation-saturation-proof.md
fd5c030dd09a7b488152e4cbc476215f1e888296b505e73892b862d02d131a47  research/jobs/B0/sol-global-pencil-20261002/sol-continuation-saturation-review.md
91d744bb23ca0f7a8b15a804ae7f3c3565836da38e6b268c111cf1337fbc8ca0  research/jobs/B0/sol-global-pencil-20261002/sol-continuation-saturation-synthesis.md
d618b54dd3cf98b96c5996d7bbf67d61bbf2371107cf998e71d9463dcc43f230  research/jobs/B0/sol-global-pencil-20261002/sol-curve-control.md
280a95a8035bf161250a7e4c300361b1a397dc2cc242ccdd9dd2d6a1c1fdc439  research/jobs/B0/sol-global-pencil-20261002/sol-gauss-manin.md
56f2abf360157b26e7c3dd8f0d449105ef0e81c3788498f3b2bbb985e68b893d  research/jobs/B0/sol-global-pencil-20261002/sol-lead-synthesis.md
eeda4b9da5313d0a79e6941690e38b6417560efc29677f6cb61efdbcc39dbf3e  research/jobs/B0/sol-global-pencil-20261002/sol-moving-infinity.md
91ea90ac64afe1fa816604c299c9ce69803acdc82ce7dc251b136958f5101912  research/jobs/B0/sol-global-pencil-20261002/sol-output-freeze.json
bba870bd3db8ab58d0899bc721fe249597ae77bcc4b297bb6408b98d731ea702  research/jobs/B0/sol-global-pencil-20261002/sol-primary-audit.md
65933e6a19edaf8a5493396f49c11e3a1087c6f96b9af7c07b62d10a29e66888  research/jobs/B0/sol-global-pencil-20261002/sol-relative-module.md
1a32f91948d082cf4bc45326b885ca386beccffe9fdf36b6e6db616a7060b348  research/jobs/B0/sol-global-pencil-20261002/sol-vanishing-cycles.md
0898d701d7464b2cdb6a17e96ef110818e46b552f98ef296d198e0b8d4b9ff4d  research/jobs/B0/sol-global-pencil-20261002/sol-whole-family-bridge.md
80b9b9ce41ad1b6563220991f1c15f3ec7b5ec413bdf2969e1b97e38facf0d32  research/jobs/B0/source-global-sol-20261002/euler-family/continuation-full-fiber.md
7cac8dabefec7742b7331cb5d8185a0c077ab3cd349545f90784737878bc2a35  research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-all-positive-falsifier.md
fb0a52c7a3b99c501a957bb1b33c00f968e7783e4b7712a59003a8903659a383  research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-all-positive-proof.md
f3ed736bce0467c6e8d0fa9e493f8252b9ee69b0c4ee116ed35ad9545a6343a4  research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-all-positive-review.md
5699daa29a4b9205f09b0758e2dc02bbcd65af93aa2f2e772647f40a13b06d02  research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-bounded-outcome.md
1a58c31294daed05e45aa933c646b90adcf3c0c05fc32aa0dd5ebccdbe605f35  research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-continuation-outcome.md
33f4d9d1d191951ab983b7fc34c76a342ee26a217c5fe8a255f8be01b0c6ebaf  research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-continuation-primitive-audit.md
c8fd4a9c6ed2422778d1c76f15d0ccd5a3eab6c1faa6598a9f0b0048bbcabe5d  research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-orbifold-fibers.md
e56eaab133272ce3d52b139c4b4cd9f3998669159735e0ca08d8ac31764dbb39  research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-whole-multiple-fibers.md
97a0b10b30a4443f1c5194be4f3830276167af67386d3ecf0e26b0ea82934c4f  research/jobs/COVERING_GLOBAL/central-gate/central-divisibility/review-independent-luna-max-campaign-20261002/review.md
ac1b88da404001b2f81d1a5a7a40e2e7218f2d4e95448b1cd7b6ba9322a891f5  research/jobs/COVERING_GLOBAL/central-gate/distinct-admission/review-independent-luna-max-campaign-20261002/review.md
31be0125ded383d89aa133f73e1a16c21765406cdd8f0a9214faf76b1d7d55d6  research/jobs/COVERING_GLOBAL/central-gate/gate-bypass/review-independent-luna-max-campaign-20261002/review.md
c626a019e64ff458521ed827992f2e0b04d2fbde103ac87374bb54aded60a659  research/jobs/COVERING_GLOBAL/central-gate/gate-reconstruction/review-independent-luna-max-campaign-20261002/review.md
48de1d9b994d0464c33a9500df1e9e54779ad01f5b75352761b2cfb087716086  research/jobs/COVERING_GLOBAL/central-gate/literal-admission/review-independent-luna-max-campaign-20261002/review.md
32bf37e5246f79ad1a4c93eead8d0288819299a130322664dad360a55d4e4867  research/jobs/COVERING_GLOBAL/central-gate/one-orbit/review-independent-luna-max-campaign-20261002/review.md
91a65a2151983e6d616522f9b1293412199a4de84cc0fd81d42550da583ba0f3  research/jobs/CROSS_LANE_BRIDGES/full-sheet-charge/orbit-index-review/review-campaign-20261002.md
8f813846592d629fd5f908f6c3d2f56c9f974956f614c5282900975c8593ef42  research/jobs/ROW8C_TOPOLOGY/uniform-topological-scope/higher-singularities/result.md
cd3d54c01db311f1cf22648e2cb233ccba04e0eeaf16aad3c22d35e466004d21  research/jobs/ROW8C_TOPOLOGY/uniform-topological-scope/multiple-cusps/campaign-20261002.md
e6f3b1c63285c02a86f47a65d1326a6004f6b5dbb891fd53f6efacf7d0614642  research/jobs/ROW8C_TOPOLOGY/uniform-topological-scope/one-cusp-uniform/campaign-20261002/op-uniform-delta.md
96664febae05e812dee66a76d36ca1f1c0af1c8acf6c6871d3d95341e2805fdc  research/jobs/ROW8C_TOPOLOGY/uniform-topological-scope/residue-degree/campaign-20261002.md
9f115707b071e2912d424f94a1dba82d21e8b1d320c84f5e0a6cecb794053cd7  research/jobs/ROW8C_TOPOLOGY/uniform-topological-scope/shared-components/campaign-20261002.md
004076844c5a918a859e5ef6527a85c2e6dece659d575d85a726d525be02191c  research/jobs/UFC/global-differentials/volume-poles/campaign-20261002/polynomial-coefficient-audit.md
1ad570ffd1351ca75a84fabbc9a10735fee541124e435887622399100df66bcd  research/jobs/UFC/vertical-target-points/exceptional-chain/exceptional-chain-accounting.md
542cdbd3751b791601ec3025ff4d1bbf491439a2e12dda82f7962e875a61ee64  research/jobs/UFC/vertical-target-points/nonempty-control/nonempty-vertical-fibre-model.md
0a741a8abb1f2a3e33599d44a992996e238924b8f9cffc19b325704e272effb9  research/jobs/UFC/vertical-target-points/vertical-coupling/campaign-20261002-result.md
8b9ba079cc0f2faa66173041979a61d3365ddb52784500dbe5c5567deb8a0850  research/jobs/UFC/vertical-target-points/vertical-different/campaign-20261002-normalizer-comparison.md
93dd219c5d0251745e2858b6681f685fc5f4f29d628c25e4091c4e99373e5d98  research/jobs/UFC/volume-discrepancy-profile/equal-pole-center/campaign-20261002/equal-pole-coefficient-specialization.md
040ef5ed7966dfb713ae238c5ec34cc998c629698b72882aaf8c45ae83fa67f6  research/jobs/VALUATIVE_DYNAMICS/normalized-curve-collision/conductor-cocycle-proof/campaign-20261002/review.md
4880f4c9c743a47154bfa26b8a21a03af147b46502c3d6d666d9a7d1b2c03ba7  research/jobs/VALUATIVE_DYNAMICS/normalized-curve-collision/normalization-basechange-proof/campaign-20261002/review.md
08acda0b551e91b0bc7be4fb666c411ad2b5b2e1a1d1a3421ed75878c4110c6c  research/jobs/VALUATIVE_DYNAMICS/normalized-curve-collision/periodic-source-curve/campaign-20261002/review.md
b0c5bb435a91490af3a10037e7087e94f9875be97162795e993b94893f8dc904  research/jobs/VALUATIVE_DYNAMICS/normalized-curve-collision/same-source-consumer/campaign-20261002/review.md
f73f4ead2b266d22b898c654e73b6e258c7eff3b51420981be5ac4c468aded1b  research/jobs/VALUATIVE_DYNAMICS/valuation-action/retained-prime-orbit/campaign-20261002/review.md
9d5fe715fb3ca61bcef5e1fb6e9e87968233c7342163bdb7bc61bdff60d03f48  research/jobs/VALUATIVE_DYNAMICS/valuation-action/retained-prime-orbit/retained-orbit-20261001.md
799d6719e76cae9b07479f124a66a675abc099e2d6e4ffde4fafdd83d2fd56f8  research/jobs/VALUATIVE_DYNAMICS/valuation-action/source-action-certificate/campaign-20261002/certificate.md
78bf2f622a6f702ce9015afbe67cdf706cfce43d6904f77629d39b211542a87f  research/jobs/VALUATIVE_DYNAMICS/valuation-action/valuation-controls/campaign-20261002/review.md
2403b7b45b43d86adcfb66f33867f70ac373db236c5f1d3fa4e8636c3657bdcd  research/jobs/VALUATIVE_DYNAMICS/valuation-action/valuation-controls/controls-20261001.md
ecefb3498adb5c2b39fdb20802dea12d76afb48ec5bf7b4a4fa1ced1fad002ac  research/jobs/W16_GLOBAL/algebra/algebra-hostile-test/result-20261001.md
f8f42f5dcc45f8f07ddf4cc5e9de6c5e13b6f27a6db24f38de33c48cb02c5adf  research/jobs/W16_GLOBAL/algebra/algebra-hostile-test/review-luna-20261002.md
9f16db3620ffc854c9f38fbc81c2bffe4b779b7b993580e7d0f8357143f14263  research/jobs/W16_GLOBAL/algebra/full-algebra-interface-review/review.md
9c0cc946c9bbcc4d3f745868e610917a8ebd2d0e161c3754193eab24061f261d  research/jobs/W16_GLOBAL/algebra/ramified-connection-obstruction/connection-tensor-generic-no-go-20261001.md
4766432db300643199633d94c50d4e262034e9e2c9aa87496d2d5daf129b4ace  research/jobs/W16_GLOBAL/algebra/ramified-connection-obstruction/review-independent-luna-20261002.md
95da44ff7745a21d3992e0a06e8dfb69f701974da4ba64e62ba45b401d7e4b05  research/jobs/W16_GLOBAL/boundary/budget-hostile-test/campaign-20261002/result.md
dd00a87305f9a4c65a4c1cd5cac79c1f315bf35ce008dfc40e00301072a01491  research/jobs/W16_GLOBAL/boundary/complete-boundary-intersection/campaign-20261002/result.md
f41ebcfba4536c14f7b2c5c55b06d88b5da949b501f5025521ab68713aaec793  research/jobs/W16_GLOBAL/boundary/complete-pencil-contact-elimination/campaign-20261002/result.md
ca50d1b871c9b2ce6534f1df2d82f5b603c93500ff62950dc68d04d6324f5312  research/jobs/W16_GLOBAL/boundary/genus-cover-defect/campaign-20261002/review.md
1d04e859cbd2f3f3665bb5b2d8d55998b824f0798818c9c1df5821619bf44001  research/jobs/W16_GLOBAL/boundary/missing-infinity-contact-coupling/campaign-20261002/result.md
9abddd90acdee53fd6d82039de5f9572757a509b17b3e2aa0e7433ac6c48638e  research/jobs/W16_GLOBAL/boundary/same-source-image-capacity/campaign-20261002/result.md
6309602daaff2c241e884b7ed1c79493c08604dae50ca2e8f2bcdbca0e6330f2  research/jobs/W16_GLOBAL/boundary/source-degree-upper-bound/campaign-20261002/result.md
```
