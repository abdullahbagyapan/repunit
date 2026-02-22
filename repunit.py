import math
from sympy import isprime

def repunit(n, b):
    """
    n: number of digits
    b: base factor
    """
    
    return int((pow(b, n) - 1) / (b - 1))

def find_repunits(max_digits, base):
    
    # R_0
    number = 0

    for i in range(1, max_digits + 1):

        # number = repunit(i, base)

        # generate repunit iteratively
        number = (number * base) + 1

        if not (isprime(i)):
            continue

        if (isprime(number)):
            print(f"The found number: {number}, base: {base}, digits: {i}")
        

find_repunits(max_digits=100, base=10)

