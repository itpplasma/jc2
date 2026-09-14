# CAS pipeline for the m=3 systems (technical package T9)

Mechanical note. No new mathematics, no status change. What a finite
computer-algebra run does and does not prove is stated in "What `[-1]` means"
below and in `AGENTS.md`, Evidence discipline: an exact certificate for a fixed
(m,n) is a proof for that (m,n) and nothing more.

SymPy's Groebner engine is not the tool for these systems (the (3,4)
coefficient system already exceeded a 180 s F5B budget,
`chart-system-m3-reduction.md` P13). The tools are msolve, Singular and
Macaulay2, all driven from one converter.

## 0. Versions and machine

| tool | version |
|---|---|
| msolve | 0.10.1 (Berthomieu, Eder, Safey El Din) |
| Singular | 4.4.1 (44105, 64 bit, Jun 30 2026), GMP 6.3.0, NTL 11.6.0, FLINT 3.6.0 |
| Macaulay2 | 1.26.06 |
| SageMath | 10.9 |
| SymPy | 1.14.0 (python3) |

Machine: 32 cores, 94 GB. Every timing below was taken with at most 16 of
those cores used by this pipeline; a second heavy msolve run of the lane was
using the rest, so the wall times are upper bounds.

## 1. The converter

`to_msolve.py` (same directory) is the single entry point. It writes msolve
input files with INTEGER coefficients from

* the saved coefficient systems `formal/m3/full_m3n4.json`,
  `reduced_m3n4.json`, `final_reduced_m3n4.json`,
  `reduced_m3n5_formulas.json`;
* the collapsed endgame family of `s-coordinate-reduction.md` section 4,
  rebuilt inside the converter from its definition.

```bash
CAS=research/general-pq-carry-20260911/controller-uniform/cas-pipeline
python3 $CAS/to_msolve.py collapsed_m3n4 --char 0     --out ~/data/jc2-scratch/m3/t9/collapsed_m3n4_Q.ms     --verify --cross-check
python3 $CAS/to_msolve.py collapsed_m3n5 --char 32003 --out ~/data/jc2-scratch/m3/t9/collapsed_m3n5_32003.ms --verify --cross-check
python3 $CAS/to_msolve.py final_reduced_m3n4 --char 0 --verify
python3 $CAS/to_msolve.py full_m3n4          --char 0 --verify
```

Output format (msolve): variables line, characteristic line, then one expanded
polynomial per line, comma separated, `^` for powers. The polynomials are
identical for every characteristic; only the second line changes. Each `.ms`
gets an `.index.json` sidecar with the generator tags and the rational
multiplier by which each stored polynomial was cleared.

`--verify` re-reads the written file with `parse_ms_file`, a scanner that
knows only the msolve grammar and shares no data structure with the writer,
and checks per polynomial: integer coefficients, content 1 (under the default
`--normalize primitive`), support equality with the source, exact equality
`parsed = lambda * source` with `lambda` recomputed from the parsed data, the
recorded multiplier, and agreement at random integer points. `--cross-check`
additionally compares a rebuilt collapsed system with the output of
`controller-uniform/collapsed_endgame_m3.py`, generator by generator up to
nonzero rational factors; that is an independent-implementation check, not a
re-run of the same code.

Conversion timings (this machine, one core):

| target | generators | variables | bytes | convert + verify |
|---|---|---|---|---|
| collapsed_m3n4 | 69 | 19 | 132125 | 0.5 s + 0.6 s |
| collapsed_m3n5 | 81 | 20 | 498237 | 1.7 s + 2.2 s |
| reduced_m3n4 | 91 | 35 | 123410 | 8.3 s + 1.0 s |
| final_reduced_m3n4 | 84 | 32 | 123509 | 27.7 s + 4.6 s |
| full_m3n4 | 168 | 62 | 1095141 | 325.5 s + 20.1 s |
| reduced_m3n5_formulas | 9 | 17 | 9992 | 0.4 s + 0.0 s |

`reduced_m3n5_formulas` is the row level of that file: the eight residual rows
`N_i - rhs_i` in the abstract variables `r, A0, A1, A2, W, Y, U, Z, X, V,
lambda4, lambda1` plus `eta*kappa-1`. The coefficient budgets of the file are
NOT imposed there. The target `reduced_m3n5` substitutes the budgets and
expands in `r` (the (3,5) analogue of `full_m3n4`); it is slow, bound it with
`--expand-timeout`.

## 2. msolve

```bash
msolve -f SYSTEM.ms -t 8            -o out.txt     # solving mode
msolve -f SYSTEM.ms -t 8 -g 2       -o out.txt     # reduced Groebner basis
msolve -f SYSTEM.ms -t 16 -v 2 -g 2 -o out.txt     # with progress output
```

* `-t N`: threads. Keep the total on this machine at or below 16 while a
  second heavy run of the lane is active.
* `-g 2`: print the reduced Groebner basis (degrevlex) instead of solving.
  `-g 1` prints the non-reduced basis. The basis is the honest output to quote
  for an emptiness statement: for an empty system it is the single element
  `1`.
* characteristic: the second line of the input file. `0` is the multi-modular
  computation over Q; a prime (we use 32003) is one modular run. A modular run
  is a necessary condition only: emptiness mod p over the algebraic closure of
  F_p does not imply emptiness over C, and a nonempty modular answer does not
  imply a rational or complex solution either. Only the char-0 run speaks
  about Q and C.
* msolve does not emit cofactors. For a Nullstellensatz certificate use
  Singular or Macaulay2 (section 3, section 4).

### What `[-1]` means

Solving mode prints `[-1]:` exactly when the input ideal is the unit ideal,
i.e. the variety is empty over the algebraic closure of the coefficient field
of the file. Equivalently, `-g 2` prints a basis of length 1 whose element is
`1`.

It means: the fixed polynomial system written in that file has no solution
over the algebraic closure.

It does not mean: any statement about a family, about other (m,n), about a
system obtained from this one by a reduction that was not itself proved
equivalent, or about the real points. It is also not a certificate object: no
cofactors are produced, and reproducing `[-1]` on a second machine is a replay,
not an independent proof. The proof artefact is the cofactor identity
`sum c_i f_i = 1` verified by expansion in a second engine.

## 3. Singular

```singular
ring R = 0,(alpha,H,z,p1,p0,c0,q2,q1,q0,z0,r1,r0,e0,c1,c2,a1,a2,kappa,eta),dp;
option(redSB);
ideal I; I[1] = ...; ...
ideal J = std(I);                 // Buchberger/slimgb over Q; slow here
LIB "modstd.lib"; ideal J = modStd(I);   // multi-modular, much faster over Q
matrix T; ideal J = liftstd(I,T);        // std with the transformation matrix
matrix C = lift(I, ideal(1));            // cofactors, needs std internally
```

* `std` over Q on the collapsed (3,4) system did not finish in 30 minutes
  (earlier controller attempt, `~/data/jc2-scratch/m3/collapsed_m3n4_lift.sing`)
  where msolve needs seconds. Over Q use `modStd`.
* `modStd` gives the basis over Q but no transformation, so it cannot produce
  cofactors by itself.
* `liftstd(I,T)` returns the standard basis `J` and the matrix `T` with
  `J = I*T`. If `J` is `1` (with `option(redSB)` the reduced basis of the unit
  ideal is exactly `1`), the first column of `T` is the Nullstellensatz
  cofactor vector. This is the cheapest route to a certificate when it
  terminates, because it needs one standard-basis computation, not a standard
  basis plus a division.
* `lift(I, ideal(1))` computes the same cofactors through an internal standard
  basis; it fails with "not liftable" when 1 is not in the ideal.
* Singular is single threaded here; `modStd` parallelises over primes with
  `option(threads)` in newer builds but was not used that way for these runs.
* Convert an `.ms` file to a Singular script mechanically: variables line to
  the `ring` declaration, `^` stays `^`, one `I[k]=...;` per polynomial.
* Two traps when writing the cofactors out. Over Q, `liftstd` returns the
  unit ideal as a nonzero CONSTANT, not as `1` (for the endgame system it
  returns `11222954799754635000`), so test `deg(J[1])==0` and divide the
  cofactor column by `leadcoef(J[1])`. And `"\n"` inside a Singular string is
  the single letter `n`: use the built-in `newline` to separate the rows of
  the output file.
* `modStd` forks one process per prime and takes every core it can see. Put
  `system("--cpus", 4);` before `LIB "modstd.lib";` to keep it inside a
  core budget.

### Multi-modular cofactors

When `liftstd` over Q is out of reach but `liftstd` mod p terminates, the
cofactors can be reconstructed: run `liftstd` for several primes, combine with
`chinrem`, reconstruct with `farey`, and then verify `sum c_i f_i = 1` by exact
expansion. The verification is what makes the result a certificate; the
modular steps are a search heuristic and need no correctness proof. On the
69-generator collapsed (3,4) system `liftstd` did not terminate mod 32003
either (section 5), so this route was not opened.

## 4. Macaulay2

```macaulay2
R = QQ[alpha,H,z,...,eta, MonomialOrder => GRevLex];
I = ideal(...);
G = gb(I, ChangeMatrix => true);
g = gens G;                       -- the basis; g_(0,0) is 1 for an empty system
M = getChangeMatrix G;            -- columns express the basis in the generators
c = M_{0};                        -- the cofactor vector when g_(0,0) == 1
sum for i from 0 to numRows c - 1 list c_(i,0) * (gens I)_(0,i)  -- must be 1
```

`ChangeMatrix => true` must be passed to `gb` itself; asking for
`getChangeMatrix` afterwards on a basis computed without it fails.

Two measured warnings.

* `ChangeMatrix => true` is the bottleneck, not the basis. On the
  15-generator, 15-variable endgame system of `review_endgame_to_msolve.py`,
  plain `gb(I)` over QQ returns the basis `1` in 0.19 s of CPU, while
  `gb(I, ChangeMatrix => true)` on the same input did not finish in 600 s.
  Singular's `liftstd` does the same job on that system in 0.82 s. For
  cofactors, try Singular first.
* Do not bound Macaulay2 with `ulimit -v`. It reserves a large virtual
  address space and dies with "out of memory trying to allocate 80 bytes"
  well below its real footprint: the 15-generator system above died that way
  under a 12 GB cap. Bound it with `timeout` and watch RSS instead.

## 5. Measured timings (14 September 2026)

Collapsed systems, fresh files from the converter, 8 threads. Only (3,4) is a
seconds-long run; (3,5) takes about ten minutes in either mode and either
characteristic.

| system | char | mode | wall | output |
|---|---|---|---|---|
| collapsed (3,4), 69 gens, 19 vars | 0 | msolve solving | 6.45 s | `[-1]` |
| collapsed (3,4) | 32003 | msolve solving | 5.77 s | `[-1]` |
| collapsed (3,4) | 0 | msolve `-g 2` | 6.70 s | basis `1` |
| collapsed (3,4) | 32003 | msolve `-g 2` | 6.63 s | basis `1` |
| collapsed (3,5), 81 gens, 20 vars | 0 | msolve solving | 660.66 s | `[-1]` |
| collapsed (3,5) | 32003 | msolve solving | 651.55 s | `[-1]` |
| collapsed (3,5) | 0 | msolve `-g 2` | 618.34 s | basis `1` |
| collapsed (3,5) | 32003 | msolve `-g 2` | 603.13 s | basis `1` |

Certificate attempts and the full (3,4) system: the exact command lines, wall
times, memory ceilings and outcomes are recorded in
`../../chris-wave-independent-reviews-20260913.md`, section "Technical package
T9 and the T1 msolve replays". Read that section before repeating an attempt;
several of them are known to exceed 45 minutes or 24 GB.

## 7. Open item: how the remaining certificates will be produced

A Nullstellensatz certificate exists and is verified for the 15-generator
endgame system (`formal/m3/certificates/`). For the 69-generator collapsed
(3,4) and the 81-generator collapsed (3,5) systems no cofactors were obtained
inside the bounds, in any of the three routes tried, and the route is not a
Groebner basis over Q. The certificates for those two systems will be produced
by **triangular cascade elimination in pole order**, the structure the hand
proof uses: the generators come from the coefficients of two Laurent
identities in `v`, the highest pole orders give the shortest relations, and
eliminating them in that order keeps the cofactors sparse instead of
generating the dense intermediate basis that Buchberger and F4 both produce
here. Do not restart a whole-system `std`, `liftstd`, `modStd` or
`ChangeMatrix` run on these two systems; the measured bounds in section 5 and
in the review note are the evidence that the generic route is the wrong one.

## 6. Scratch layout

Large outputs stay outside the repository:

```
~/data/jc2-scratch/m3/           collapsed_endgame_m3.py outputs (n = 4..11)
~/data/jc2-scratch/m3/t9/        this pipeline: .ms files, .index.json,
                                 msolve outputs, Singular/Macaulay2 scripts
                                 and logs, certificate attempts
```

Nothing above 2 MB is committed. A certificate that is small enough goes to
`formal/m3/certificates/` with its SHA256 recorded in the review note.
