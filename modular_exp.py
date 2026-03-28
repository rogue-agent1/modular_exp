#!/usr/bin/env python3
"""modular_exp - Modular arithmetic operations."""
import sys
def mod_pow(base, exp, mod):
    result = 1; base %= mod
    while exp > 0:
        if exp & 1: result = result * base % mod
        exp >>= 1; base = base * base % mod
    return result
def mod_inverse(a, m):
    g, x, _ = extended_gcd(a, m)
    if g != 1: return None
    return x % m
def extended_gcd(a, b):
    if a == 0: return b, 0, 1
    g, x, y = extended_gcd(b % a, a)
    return g, y - (b // a) * x, x
if __name__ == "__main__":
    if len(sys.argv) < 4: print("Usage: modular_exp <base> <exp> <mod> [--inverse]"); sys.exit(1)
    b, e, m = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    if "--inverse" in sys.argv:
        inv = mod_inverse(b, m)
        print(f"{b}^(-1) mod {m} = {inv}" if inv else f"No inverse for {b} mod {m}")
    else:
        print(f"{b}^{e} mod {m} = {mod_pow(b, e, m)}")
