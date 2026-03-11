#!/usr/bin/env python3
"""Prime number tools — sieve, factorization, primality test."""
import sys, math
def sieve(n):
    if n < 2: return []
    s = [True] * (n+1); s[0] = s[1] = False
    for i in range(2, int(n**0.5)+1):
        if s[i]:
            for j in range(i*i, n+1, i): s[j] = False
    return [i for i, v in enumerate(s) if v]
def factorize(n):
    factors = []; d = 2
    while d * d <= n:
        while n % d == 0: factors.append(d); n //= d
        d += 1
    if n > 1: factors.append(n)
    return factors
def is_prime(n):
    if n < 2: return False
    if n < 4: return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i+2) == 0: return False
        i += 6
    return True
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Primes < 100: {sieve(100)}")
        print(f"Factors of 360: {factorize(360)}")
    elif sys.argv[1] == "sieve":
        n = int(sys.argv[2]); p = sieve(n)
        print(f"{len(p)} primes ≤ {n}: {p[:20]}{'...' if len(p)>20 else ''}")
    elif sys.argv[1] == "factor":
        n = int(sys.argv[2]); print(f"{n} = {' × '.join(map(str, factorize(n)))}")
    elif sys.argv[1] == "check":
        n = int(sys.argv[2]); print(f"{n} is {'prime' if is_prime(n) else 'composite'}")
