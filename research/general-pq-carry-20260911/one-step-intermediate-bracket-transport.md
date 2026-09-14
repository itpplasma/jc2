# First intermediate bracket transport for a square-compatible lift

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This isolates the first intermediate row left open by the pure-monomial
infinity countercontrol. It is a transport lemma for one-step lifts of the
saturated balanced leading family, not a claim that every higher lift has this
form.

## 1. Saturated leading data and one-step lift

Let `delta>0`, let `h>=1`, and put `rho=2h`. Use

    G=D T^3,
    r=D S^3,
    q=gamma D T S^2,
    n=(gamma^2/6)D T^2 S,
    gamma^3=36,

with nonzero polynomials `D,T,S`. Consider a first correction which is
square-compatible at order `x^h` and has no order-`h` correction in `G` or
`r`:

    U=n+x^h T L+O(x^(h+1)),
    Q=q+x^h (gamma^2/3)S L+O(x^(h+1)),
    H=G+O(x^(h+1)),
    R=r+O(x^(h+1)),                              (1)

where `L!=0`. The displayed coefficients are forced by the order-`h`
linearization `2n(TL)=G((gamma^2/3)SL)` of `U^2=HQ+R`.

Use the normalized balanced bracket

    B=(xU_x-(2delta-rho)U)Q_w
      -U_w(xQ_x-(3delta-2rho)Q)
      -2((xH_x-delta H)R_w
         -H_w(xR_x-(4delta-3rho)R)).                    (2)

The saturated leading row is zero. Extracting the first lift row gives

    **[x^h]B = gamma*T*S^2 * M,**                        (3)

where

    M=(4delta-7h)T S L D'
      +(13delta-21h)D S L T'
      -2delta D T L S'
      -delta D T S L'.                                  (4)

No division by `D`, `T`, `S` or `L` is needed for (3)-(4).

## 2. Exact vanishing criterion

Because the polynomial ring is a domain and the displayed leading factors are
nonzero,

    [x^h]B=0  iff  M=0.                                  (5)

In the fraction field this is the logarithmic equation

    delta L'/L
      +2delta S'/S
      =(4delta-7h)D'/D+(13delta-21h)T'/T.                (6)

Equivalently, for every irreducible polynomial `pi`,

    delta*(ord_pi(L)+2ord_pi(S))
      =(4delta-7h)ord_pi(D)+(13delta-21h)ord_pi(T).      (7)

This valuation form retains common factors of `D` and `T`; no coprimality
between those factors is assumed. The stratum `L=0` is outside the
first-nonzero-lift hypothesis and remains separate.

## 3. Fixed-remainder degree discriminator

If the one-step lift keeps the remainder exactly at this order, so that

    T^2 L^2=D S^3,                                      (8)

then a vanishing first row also forces

    **3delta*deg(S)
      =7(delta-2h)deg(D)+14(2delta-3h)deg(T).**          (9)

Indeed (8) gives `2 deg L=deg D+3 deg S-2 deg T`, while (6), compared at
infinity, gives

    delta*(deg L+2 deg S)
      =(4delta-7h)deg D+(13delta-21h)deg T.

Equation (9) is only a necessary resonance condition. It does not discard
the resonance without further endpoint or higher-row information.

## 4. Pure-monomial control recovered

For the infinite control in `pure-monomial-infinity-balance-countercontrol.md`,

    delta=4M, h=M,
    T=w^(2M)-1,
    E=w^(2M)(w^(3M)-2),
    D=T^2E^2,
    S=1,
    L=E,

equation (4) becomes

    M_row=7M*D*(7E*T'+2T*E'),

and hence (3) is

    [x^M]B
      =7M*gamma*T^3E^2*(7E*T'+2T*E').                  (10)

The parenthesis is nonzero because it would otherwise make
`(T^7E^2)'=0`. Thus the previous hostile control is the generic
non-resonant outcome of the transport lemma, not an isolated expansion.

More generally, retain the same pure-monomial shape but allow any positive
one-step order `h` while keeping `delta=4M` and

    D=T^2E^2,
    S=1,
    L=E,

with coprime nonconstant `T,E`. Then (4) reduces to

    M_row=7D*((3delta-5h)E T'+(delta-2h)T E').           (11)

If this vanished, the logarithmic equation would have a pole at every root of
`T` unless `3delta-5h=0`, and a pole at every root of `E` unless
`delta-2h=0`. Both cannot hold for positive `delta`. Therefore the first
intermediate row is nonzero for every positive `h` in this coprime
pure-monomial family. The earlier row (10) is the specialization `h=M`.

## 5. Scope and next use

The lemma controls only the first square-compatible correction with no
order-`h` change in the leading pair. A genuine branch may have simultaneous
common-root or remainder corrections, and those terms require the full
transport equation. Equation (7) and the degree resonance (9) identify the
exact exceptional strata that the next-row calculation must retain.

The result supplies a family-level intermediate-bracket test, but it does not
close the saturated balance producer, prove global polynomial descent, or
resolve the pure-monomial infinity stratum in full.

Exact replay:
`check_one_step_intermediate_bracket_transport.py`.
