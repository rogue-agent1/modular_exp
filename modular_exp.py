#!/usr/bin/env python3
"""Modular exponentiation — fast power mod for cryptography."""
import sys
def mod_pow(base, exp, mod):
    result = 1; base %= mod
    while exp > 0:
        if exp & 1: result = result * base % mod
        exp >>= 1; base = base * base % mod
    return result
def mod_inv(a, m):
    g, x, _ = extended_gcd(a, m)
    return x % m if g == 1 else None
def extended_gcd(a, b):
    if a == 0: return b, 0, 1
    g, x, y = extended_gcd(b % a, a)
    return g, y - (b // a) * x, x
if __name__ == "__main__":
    if len(sys.argv) == 4:
        b, e, m = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
        print(f"{b}^{e} mod {m} = {mod_pow(b, e, m)}")
    else:
        print("Examples:")
        for b, e, m in [(2,10,1000),(3,13,7),(7,256,13),(123456789,987654321,1000000007)]:
            print(f"  {b}^{e} mod {m} = {mod_pow(b, e, m)}")
        print(f"\n  Modular inverse of 3 mod 11 = {mod_inv(3, 11)}")
        print(f"  Verification: 3 * {mod_inv(3, 11)} mod 11 = {3 * mod_inv(3, 11) % 11}")
