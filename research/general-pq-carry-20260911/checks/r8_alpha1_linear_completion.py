#!/usr/bin/env python3
"""Stratum-safe linear preprocessing of the quadratic R8-8 presentation.

Only nonzero rational CONSTANT pivots are divided out. No Groebner bases.
Prediction: affine substitution keeps degree <=2 and preserves the complete
solution scheme; no size reduction or emptiness is assumed in advance.
Run --check for derivative-based replay; use --b --a --e --P --Q --output FILE
for a reduced characteristic-zero msolve input and its reconstruction witness.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
from time import perf_counter
from r8_alpha1_quadratic_completion import Label, Polynomial, System, evaluate


def clean(poly):
    return {mon: value for mon, value in poly.items() if value}


def combine(left, right, factor=F(1)):
    out=dict(left)
    for mon,value in right.items():
        out[mon]=out.get(mon,0)+factor*value
        if not out[mon]: del out[mon]
    return out


def product(left,right):
    out={}
    for a,x in left.items():
        for b,y in right.items():
            mon=tuple(sorted(a+b))
            out[mon]=out.get(mon,0)+x*y
    return clean(out)


def substitute(poly, substitutions, cache=None):
    out={}
    if cache is None: cache={}
    for mon,coefficient in poly.items():
        if mon not in cache:
            value={(): F(1)}
            for i in mon:
                value=product(value,substitutions.get(i,{(i,):F(1)}))
            cache[mon]=value
        out=combine(out,cache[mon],coefficient)
    return out


def primitive(poly):
    """Return primitive integer row and factor: old row = factor*new row."""
    if not poly: return {},F(1)
    denom=1
    for value in poly.values(): denom=lcm(denom,F(value).denominator)
    ints={mon:int(value*denom) for mon,value in poly.items()}
    common=0
    for value in ints.values(): common=gcd(common,abs(value))
    first=min(ints,key=lambda mon:(-len(mon),mon))
    if ints[first]<0: common=-common
    return {mon:value//common for mon,value in ints.items()}, F(common,denom)


def linear_basis(rows):
    basis={}
    for name,poly in rows:
        if any(len(mon)>1 for mon in poly): continue
        row={mon:F(value) for mon,value in poly.items()}
        while row:
            variables=[mon[0] for mon in row if mon]
            if not variables:
                return basis,(name,row)
            pivot=max(variables)
            coefficient=row[(pivot,)]
            if pivot in basis:
                row=combine(row,basis[pivot],-coefficient)
            else:
                basis[pivot]={mon:value/coefficient for mon,value in row.items()}
                break
    return basis,None


class Reduced:
    def __init__(self,system: System):
        self.system=system
        self.rows=system.rows
        self.witness={}
        self.rounds=[]
        while True:
            basis,contradiction=linear_basis(self.rows)
            if contradiction:
                # Retain all current rows as evidence; do not invent cofactors.
                self.contradiction=contradiction[0]
                break
            if not basis:
                self.contradiction=None
                break
            substitutions={}
            for pivot,row in sorted(basis.items()):
                rhs={mon:-value for mon,value in row.items() if mon!=(pivot,)}
                substitutions[pivot]=substitute(rhs,substitutions)
            self.witness={i:substitute(expr,substitutions) for i,expr in self.witness.items()}
            self.witness.update(substitutions)
            cache={}
            rows=[]
            seen=set()
            for name,row in self.rows:
                transformed,_=primitive(substitute(row,substitutions,cache))
                if transformed:
                    key=tuple(sorted(transformed.items()))
                    if key not in seen:
                        seen.add(key)
                        rows.append((name,transformed))
            self.rows=rows
            self.rounds.append(len(substitutions))
        self.live=[i for i in range(len(system.names)) if i not in self.witness]

    def statistics(self):
        return {"variables":len(self.live),"equations":len(self.rows),
                "linear_variables_eliminated":len(self.witness),"pivots_per_round":self.rounds,
                "maximum_degree":max((len(mon) for _,row in self.rows for mon in row),default=0),
                "constant_contradiction":self.contradiction}

    def write(self,target: Path):
        target.parent.mkdir(parents=True,exist_ok=True)
        with target.open("w",encoding="utf-8",newline="\n") as handle:
            handle.write(",".join(self.system.names[i] for i in self.live)+"\n0\n")
            for j,(_,row) in enumerate(self.rows):
                handle.write(self.system.text(row)+(",\n" if j+1<len(self.rows) else "\n"))
        target.with_suffix(target.suffix+".rows.txt").write_text(
            "\n".join(f"{i+1} {name}" for i,(name,_) in enumerate(self.rows))+"\n",encoding="utf-8")
        data={"scope":"Unmarked R8-8; exact affine reconstruction, no parameter divisions.",
              "label":self.system.label.__dict__,"statistics":self.statistics(),
              "live":[self.system.names[i] for i in self.live],
              "eliminated":{self.system.names[i]:[
                  {"coefficient":str(value),"monomial":[self.system.names[k] for k in mon]}
                  for mon,value in sorted(poly.items())] for i,poly in sorted(self.witness.items())}}
        target.with_suffix(target.suffix+".witness.json").write_text(
            json.dumps(data,indent=2)+"\n",encoding="utf-8")


def check():
    import sympy as sp
    start=perf_counter()
    checks=0
    r,v=sp.symbols("r v")
    for label in (Label(4,1,1,1,2),Label(8,2,1,5,1),Label(4,1,0,1,1)):
        system=System(label)
        reduced=Reduced(system)
        if reduced.contradiction:
            raise AssertionError("Unexpected constant contradiction; requires separate certification.")
        if reduced.statistics()["maximum_degree"]>2:
            raise AssertionError("Affine reduction raised polynomial degree.")
        checks+=1
        # Every original equation is reconstructed, including every source row.
        canonical={tuple(sorted(row.items())):row for _,row in reduced.rows}
        transforms={}
        cache={}
        for name,row in system.rows:
            raw=substitute(row,reduced.witness,cache)
            normalized,factor=primitive(raw)
            if normalized and tuple(sorted(normalized.items())) not in canonical:
                raise AssertionError(f"Original row missing after reconstruction: {name}")
            transforms[name]=(normalized,factor)
            checks+=1
        # Independent oracle: lift deterministic values, then differentiate F,G.
        for seed in (1,4):
            values=[F((i*11+seed)%5-2) for i in range(len(system.names))]
            for i,expr in reduced.witness.items(): values[i]=evaluate(expr,values)
            def coordinate(table):
                return sp.Poly.from_dict({point:(1 if tok is None else sp.Rational(values[tok]))
                                         for point,tok in table.items()},(r,v),domain=sp.QQ)
            f,g=coordinate(system.f),coordinate(system.g)
            direct=f.diff(r)*g.diff(v)-f.diff(v)*g.diff(r)
            direct-=sp.Poly(label.m*label.C*sp.Rational(values[system.y[label.N]])*
                            (r+v+1)**(label.b-2),r,v,domain=sp.QQ)
            oracle=direct.as_dict()
            for point,row in system.jacobian.items():
                normalized,factor=transforms[f"J_{point[0]}_{point[1]}"]
                computed=factor*evaluate(normalized,values)
                if oracle.get(point,0)!=computed:
                    raise AssertionError(f"Direct reconstructed Jacobian failed at {point}")
                checks+=1
            if set(oracle)-set(system.jacobian):
                raise AssertionError("A source/Jacobian row was omitted.")
        print("PASS reduced",label,reduced.statistics())
    elapsed=perf_counter()-start
    if elapsed>=60: raise AssertionError("60-second checker cap")
    print(f"PASS: {checks} exact reconstruction/direct-derivative checks in {elapsed:.3f} s")
    print("No Groebner bases, no variable pivots, no emptiness claim.")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    for name in ("b","a","e","P","Q"): parser.add_argument("--"+name,type=int)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    if args.check or args.output is None:
        check(); return
    if any(getattr(args,name) is None for name in ("b","a","e","P","Q")):
        parser.error("Export requires --b --a --e --P --Q and --output.")
    start=perf_counter()
    system=System(Label(args.b,args.a,args.e,args.P,args.Q))
    reduced=Reduced(system)
    reduced.write(args.output)
    print(reduced.statistics())
    print(f"Wrote {args.output.stat().st_size} bytes in {perf_counter()-start:.3f} s; NOT solved.")


if __name__=="__main__": main()
