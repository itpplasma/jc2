#!/usr/bin/env python3
"""Exact all-profile R8-8 completion producer and checker; no Groebner bases.

Predictions, fixed before the checks:
  * every exported equation has ordinary degree at most two;
  * the last profile row is m*N*yN-(n*K-m*L)*xK*yL;
  * both K=3 types give exactly their original coefficient envelope;
  * EVERY Jacobian coefficient agrees with direct SymPy differentiation;
  * both b=3 calibration roots survive; their bare faces fail the full source.

This is a presentation theorem, NOT an emptiness certificate. Extra literal
marks are not included. The default --check mode must finish in 60 seconds.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from math import factorial, gcd
from pathlib import Path
from time import perf_counter

Monomial = tuple[int, ...]
Polynomial = dict[Monomial, int]
Token = int | None  # None denotes the constant 1, not a missing coefficient.


@dataclass(frozen=True)
class Label:
    b: int
    a: int
    e: int
    P: int
    Q: int

    def __post_init__(self) -> None:
        if self.b < 3 or self.a < 1 or self.e not in (0, 1):
            raise ValueError("Require b>=3, a>=1, e in {0,1}.")
        if self.P < 1 or self.Q < 1 or gcd(self.P, self.Q) != 1:
            raise ValueError("Require positive coprime P,Q.")
        if not (self.c > self.a or (self.c == self.a and self.e == 1)):
            raise ValueError("Require c>a, or c=a and e=1.")
        if (self.b*self.a-self.e) % self.P or (self.b*self.c-1+self.e) % self.P:
            raise ValueError("The central equations must have integral K,L.")
        if self.K < 1 or self.L < 1 or not (2 <= self.m < self.n):
            raise ValueError("Require positive K,L and 2<=m<n.")
        if gcd(self.m, self.n) != 1:
            raise ValueError("Require gcd(m,n)=1; no determinant-one shortcut.")

    @property
    def c(self): return self.b-1-self.a
    @property
    def K(self): return (self.b*self.a-self.e)//self.P
    @property
    def L(self): return (self.b*self.c-1+self.e)//self.P
    @property
    def m(self): return self.K*self.Q+self.a
    @property
    def n(self): return self.L*self.Q+self.c
    @property
    def R(self): return self.b*self.Q+self.P
    @property
    def C(self): return self.b*(self.b-1)-1
    @property
    def N(self): return self.K+self.L


def add(poly: Polynomial, coefficient: int, *tokens: Token) -> None:
    if not coefficient:
        return
    mon = tuple(sorted(t for t in tokens if t is not None))
    value = poly.get(mon, 0) + coefficient
    if value:
        poly[mon] = value
    else:
        poly.pop(mon, None)


def support(label: Label, d: int) -> list[tuple[int, int]]:
    """Exact envelope, using integer lower bounds, including its unique top."""
    out = []
    for i in range(d):
        numerator = label.R*i-label.P*d
        low = max(0, -((-numerator)//label.Q))
        out.extend((i, h) for h in range(low, label.b*d))
    out.append((d, label.b*d))
    return out


class System:
    def __init__(self, label: Label, sigma: int = 1, tau: int = 1):
        self.label, self.sigma, self.tau = label, sigma, tau
        self.names: list[str] = []
        self.x = {h: self.variable(f"x{h}") for h in range(1, label.K+1)}
        self.y = {h: self.variable(f"y{h}") for h in range(1, label.L+1)}
        self.y[label.N] = self.variable(f"y{label.N}")
        self.rows: list[tuple[str, Polynomial]] = []
        self.q = (label.n-1)//label.m
        self.f, self.raw_f = self.coordinate(label.m, label.K, self.x, "f", {(0, 0)})
        gpivots = {(j*label.m, label.b*j*label.m) for j in range(self.q+1)}
        self.g, self.raw_g = self.coordinate(label.n, label.L, self.y, "g", gpivots)
        z = self.variable("zinv")
        # The omitted middle y's are the prescribed zero profile coefficients.
        for j in range(1, label.N+1):
            row: Polynomial = {}
            if j in self.y:
                add(row, label.m*j, self.y[j])
            for h in range(1, min(label.K, j)+1):
                lower = j-h
                if lower == 0 or lower in self.y:
                    add(row, -((label.n+label.m)*h-label.m*j),
                        self.x[h], None if lower == 0 else self.y[lower])
            if row:
                self.rows.append((f"profile_{j}", row))
        inverse: Polynomial = {}
        add(inverse, 1, z, self.y[label.N])
        add(inverse, -1)
        self.rows.append(("nonzero_source", inverse))
        jr: dict[tuple[int, int], Polynomial] = defaultdict(dict)
        for (i, h), fc in self.f.items():
            for (j, k), gc in self.g.items():
                determinant = i*k-h*j
                if determinant:
                    add(jr[(i+j-1, h+k-1)], determinant, fc, gc)
        s = label.b-2
        for i in range(s+1):
            for h in range(s+1-i):
                rest = s-i-h
                coefficient = factorial(s)//(factorial(i)*factorial(h)*factorial(rest))
                coefficient *= sigma**h*tau**rest
                add(jr[(i, h)], -label.m*label.C*coefficient, self.y[label.N])
        self.jacobian = {key: row for key, row in sorted(jr.items()) if row}
        for (i, h), row in self.jacobian.items():
            self.rows.append((f"J_{i}_{h}", row))

    def variable(self, name: str) -> int:
        index = len(self.names)
        self.names.append(name)
        return index

    def coordinate(self, d: int, degree: int, profile: dict[int, int],
                   prefix: str, zeros: set[tuple[int, int]]):
        ties = {(d-j*self.label.Q, self.label.b*(d-j*self.label.Q)-j*self.label.P):
                (None if j == 0 else profile[j]) for j in range(degree+1)}
        out = {}
        count = 0
        for point in support(self.label, d):
            if point in ties:
                if point in zeros:
                    raise AssertionError("Gauge pivot unexpectedly lies on the face.")
                out[point] = ties[point]
            else:
                count += 1
                if point not in zeros:
                    out[point] = self.variable(f"{prefix}_{point[0]}_{point[1]}")
        if set(ties)-set(out):
            raise AssertionError("A prescribed tie is outside the envelope.")
        return out, count

    def relative_module(self):
        """Exact M(left)*right=rhs; each matrix/rhs entry is affine in left.

        No rank is selected. Solving this module requires every consistent
        rank stratum, not just the locus of maximal matrix rank.
        """
        left = {i for i,name in enumerate(self.names)
                if name.startswith(("x", "f_")) or name == "zinv"}
        right = set(range(len(self.names)))-left
        matrix = []
        rhs = []
        for _,row in self.rows:
            entries = {}
            target: Polynomial = {}
            for mon,coefficient in row.items():
                rindices = tuple(i for i in mon if i in right)
                lindices = tuple(i for i in mon if i in left)
                if len(rindices)>1 or len(lindices)>1:
                    raise AssertionError("The original system is not affine bilinear.")
                if rindices:
                    add(entries.setdefault(rindices[0],{}),coefficient,*lindices)
                else:
                    add(target,-coefficient,*lindices)
            matrix.append(entries)
            rhs.append(target)
        return sorted(left), sorted(right), matrix, rhs

    def statistics(self) -> dict[str, int]:
        return {"b": self.label.b, "K": self.label.K, "L": self.label.L,
                "Q": self.label.Q, "m": self.label.m, "n": self.label.n,
                "raw_free_coefficients": self.raw_f+self.raw_g,
                "gauge_variables_removed": self.q+2,
                "variables": len(self.names), "equations": len(self.rows),
                "jacobian_rows": len(self.jacobian),
                "maximum_degree": max(len(mon) for _, row in self.rows for mon in row)}

    def text(self, poly: Polynomial) -> str:
        parts = []
        for mon, coefficient in sorted(poly.items(), key=lambda item: (-len(item[0]), item[0])):
            value = "*".join([str(abs(coefficient))]+[self.names[i] for i in mon])
            parts.append(("-" if coefficient < 0 else "+")+value)
        return "".join(parts).lstrip("+") or "0"

    def write(self, target: Path) -> None:
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(",".join(self.names)+"\n0\n")
            for index, (_, row) in enumerate(self.rows):
                handle.write(self.text(row)+( ",\n" if index+1 < len(self.rows) else "\n"))
        target.with_suffix(target.suffix+".rows.txt").write_text(
            "\n".join(f"{i+1} {name}" for i, (name, _) in enumerate(self.rows))+"\n",
            encoding="utf-8")


def evaluate(poly: Polynomial, values: list) -> object:
    result = 0
    for mon, coefficient in poly.items():
        term = coefficient
        for i in mon:
            term *= values[i]
        result += term
    return result


def check() -> None:
    import sympy as sp
    start = perf_counter()
    r, v, u = sp.symbols("r v u")
    count = 0

    def require(ok: bool, text: str):
        nonlocal count
        count += 1
        if not ok:
            raise AssertionError(text)

    # Direct binomial expansion is independent of the producer's recurrence.
    for label in (Label(4,1,1,1,2), Label(8,2,1,5,1), Label(4,1,0,1,1)):
        nu = sp.Rational(label.n, label.m)
        aa = sum(sp.Integer((h % 3)-1)*u**h for h in range(1, label.K+1))
        coefficients = [sp.S.One]+[sp.S.Zero]*label.N
        power = sp.Poly(1,u)
        ap = sp.Poly(aa,u)
        for j in range(1, label.N+1):
            power *= ap
            choose = sp.binomial(nu,j)
            for (degree,), value in power.terms():
                if degree <= label.N:
                    coefficients[degree] += choose*value
        for j in range(1,label.N+1):
            rhs = sum(((label.n+label.m)*h-label.m*j)*((h % 3)-1)*coefficients[j-h]
                      for h in range(1,min(label.K,j)+1))
            require(label.m*j*coefficients[j] == rhs, "independent profile recurrence")
        system = System(label)
        stats = system.statistics()
        require(stats["maximum_degree"] == 2, "all equations quadratic")
        require(stats["variables"] == stats["raw_free_coefficients"]-(system.q+2)+label.K+label.L+2,
                "complete variable accounting")
        for d in (label.m, label.n):
            independent = {(d,label.b*d)} | {(i,h) for i in range(d) for h in range(label.b*d)
                                           if label.R*i-label.Q*h <= label.P*d}
            require(set(support(label,d)) == independent, "independent full support")
        last = dict(system.rows)[f"profile_{label.N}"]
        expected: Polynomial = {}
        add(expected,label.m*label.N,system.y[label.N])
        add(expected,-(label.n*label.K-label.m*label.L),system.x[label.K],system.y[label.L])
        require(last == expected, "endpoint/nonzero-source identity")
        # Arbitrary coefficients, many zeros; NOT claimed to solve profile equations.
        values = [((17*i+3) % 7)-3 for i in range(len(system.names))]
        left,right,matrix,rhs = system.relative_module()
        for (_,row),entries,target in zip(system.rows,matrix,rhs):
            value=sum(evaluate(coef,values)*values[j] for j,coef in entries.items())
            require(value-evaluate(target,values)==evaluate(row,values),
                    "complete relative-module reconstruction")
        def coordinate(table):
            return sp.Poly.from_dict({point: (1 if tok is None else values[tok])
                                     for point,tok in table.items()}, (r,v), domain=sp.ZZ)
        f,g = coordinate(system.f),coordinate(system.g)
        direct = f.diff(r)*g.diff(v)-f.diff(v)*g.diff(r)
        direct -= sp.Poly(label.m*label.C*values[system.y[label.N]]*(r+v+1)**(label.b-2),r,v)
        oracle = direct.as_dict()
        for point in set(oracle)|set(system.jacobian):
            require(oracle.get(point,0) == evaluate(system.jacobian.get(point,{}),values),
                    f"full direct Jacobian at {point}")
        print("PASS full system", stats)

    # Genuine profile calibrations, BOTH roots. No new B16 exclusion is inferred.
    for root in (sp.Rational(1,5),sp.Rational(2,5)):
        label=Label(3,1,1,1,2)
        system=System(label)
        values=[sp.S.Zero]*len(system.names)
        values[system.x[1]],values[system.x[2]]=1,root
        ap=sp.Poly(u+root*u**2,u)
        power=sp.Poly(1,u)
        beta=[sp.S.One]+[sp.S.Zero]*label.N
        for j in range(1,label.N+1):
            power*=ap
            for (degree,),value in power.terms():
                if degree<=label.N:
                    beta[degree]+=sp.binomial(sp.Rational(label.n,label.m),j)*value
        for j,index in system.y.items(): values[index]=beta[j]
        values[system.names.index("zinv")]=1/beta[label.N]
        for name,row in system.rows:
            if not name.startswith("J_"):
                require(evaluate(row,values)==0,"both profile roots retained")
        nonzero={point:evaluate(row,values) for point,row in system.jacobian.items()
                 if evaluate(row,values)!=0}
        scale=label.m*label.C*beta[label.N]
        require(nonzero == {(0,0):-scale,(0,1):-scale},"bare face fails complete source")

    # Direct hostile controls: none is silently accepted by a few matched rows.
    cp=r+v**3
    cq=v+cp**2
    require(sp.expand(sp.diff(cp,r)*sp.diff(cq,v)-sp.diff(cp,v)*sp.diff(cq,r))==1,
            "automorphism Jacobian")
    h=r*v+r**2
    require(sp.expand(sp.diff(h**2,r)*sp.diff(h**3,v)-sp.diff(h**2,v)*sp.diff(h**3,r))==0,
            "Jacobian-zero composition")
    cc=r**2*v*(v+1)**3
    dd=r*v*(v+1)
    require(sp.expand(sp.diff(cc,r)*sp.diff(dd,v)-sp.diff(cc,v)*sp.diff(dd,r)-cc)==0,
            "Abhyankar full Jacobian")
    elapsed=perf_counter()-start
    require(elapsed<60,"60-second checker cap")
    print(f"PASS: {count} exact checks in {elapsed:.3f} s; no Groebner bases")
    print("Presentation only; no terminal emptiness certificate and no archived-fixture replay.")


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    for name in ("b","a","e","P","Q"):
        parser.add_argument("--"+name,type=int)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    if args.check or args.output is None:
        check()
        return
    if any(getattr(args,name) is None for name in ("b","a","e","P","Q")):
        parser.error("Export requires --b --a --e --P --Q and --output.")
    start=perf_counter()
    system=System(Label(args.b,args.a,args.e,args.P,args.Q))
    system.write(args.output)
    print(system.statistics())
    print(f"Wrote {args.output.stat().st_size} bytes in {perf_counter()-start:.3f} s; NOT solved.")


if __name__=="__main__":
    main()
