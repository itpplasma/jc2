#!/usr/bin/env python3
"""Print exact formulas for the finite-cover and exact-J controls."""

from math import factorial


def main() -> None:
    print("FINITE DOUBLE-COVER CONTROL")
    print("R=C[P,Q] -> A=C[z,Q], P=z^2; theta=z; F(T)=T^2-P")
    print("F_T(theta)=2z; N_deltaP(theta)=F_P(theta)=-1")
    print("delta_P(theta)=-N/F_T=1/(2z)")
    print("v_(z)(N)=0, v_(z)(F_T)=1, v_(z)(delta_P theta)=-1")
    print("Norm(2z)=-4P; Disc(T^2-P)=4P; sign=(-1)^(2*1/2)=-1")
    print("Jac(z^2,Q)=2z, so this is not a Keller pair.")
    print()

    print("EXACT-J IDENTITY CONTROL")
    print("P=x, Q=y, kappa=1; delta_P=partial_x")
    print("n | coefficient of x^(-n-1) | v_(x=0)(delta_P^n(1/x))")
    for n in range(6):
        coefficient = (-1) ** n * factorial(n)
        print(f"{n} | {coefficient} | {-n - 1}")


if __name__ == "__main__":
    main()
