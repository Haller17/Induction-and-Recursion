# Discrete Structures (CSCI 220)
# July 2024
# Assignment 7 - Induction and Recursion
# Andrew Haller



from random import randint
import math


#[1] (Slides 29-30) Define a function find_postage(amount) that takes an amount of postage and returns the
# breakdown of 4-cent and 5-cent stamps to use. Note: If n ≥ 12, it should always give a solution. If n < 12,
# it should try to solve it for those cases that still work, and return "n/a" for those cases that don't work.

def q1():
    print("Q1: Postage Stamp Problem")
    for amount in range(12, 41):
        p = {4: 0, 5: 0}
        find_postage(amount, p)
        print("Postage for", amount, "is", p)


def q2():
    print("Q2 - Fibonacci Numbers")
    for n in range(0, 10):
        print("The ", n, "Fibonacci number is ", fib_recursive(n), fib_iterative(n), fib_formula(n))


#[2] (Slide 38) Define a function fib_recursive(n) that recursively calculates the n-th Fibonacci number,
#including base cases for n = 0 and n = 1. Then define a second function fib_formula(n) that uses the following formula
# to calculate the n-th Fibonacci number. You will need to import package math to find the square roots (sqrt).
# Finally, make sure to use the int function to convert the floating point number to an integer result.

def fib_recursive(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_iterative(n):
    f0 = 0
    f1 = 1
    if n == 0:
        return f0
    elif n == 1:
        return f1
    else:
        for i in range(2, n + 1):
            temp = f0
            f0 = f1
            f1 = temp + f1
        return f1


def fib_formula(n):
    sqrt5 = math.sqrt(5)
    p1 = ((1 + sqrt5) / 2) ** n
    p2 = ((1 - sqrt5) / 2) ** n
    return int(round((1 / sqrt5) * (p1 - p2)))


def find_postage(amount, p):
    if amount == 12:
        p[4] += 3
        p[5] += 0
    elif amount == 13:
        p[4] += 2
        p[5] += 1
    elif amount == 14:
        p[4] += 1
        p[5] += 2
    elif amount == 15:
        p[4] += 0
        p[5] += 3
    else:
        p[4] += 1
        find_postage(amount - 4, p)


#[4] (Slide 28) Define a function prime_factorization(n) that returns the prime factors of n.
# If n is prime, the list is just [n].

def is_prime(n):
    if n > 1:
        for i in range(2, (n // 2) + 1):
            if (n % i) == 0:
                return False
        else:
            return True
    else:
        return False


def prime_factorization(n, factors):
    if is_prime(n):
        factors.append(n)
    else:
        for i in range(2, n):
            if is_prime(i) and n % i == 0:
                factors.append(i)
                prime_factorization(n // i, factors)
                return


def q4():
    for i in range(2, 101):
        factors = []
        prime_factorization(i, factors)
        print("Prime Factorization of", i, "is", factors)


#[5] Define a function gcd(a, b) that computes the gcd as the product of the common prime factors of a and b.

def my_gcd(a, b):
    pfa = []
    prime_factorization(a, pfa)
    pfb = []
    prime_factorization(b, pfb)
    product = 1
    for f in pfa:
        if f in pfb:
            index = pfb.index(f)
            product *= f
            pfb.pop(index)
    return product


def q5():
    for i in range(10):
        a = randint(1, 100)
        b = randint(1, 100)
        print("my_gcd", a, b, my_gcd(a, b), gcd_recursive(a, b), math.gcd(a, b))


#[6] (Slide 63) Define a function gcd_recursive(a, b) using the reduction gcd(a, b) = gcd(b mod a, a) and the condition gcd(0, b) = b when b > 0.

def gcd_recursive(a, b):
    if a == 0 and b > 0:
        return b
    else:
        return gcd_recursive(b % a, a)


#[8] (Slide 44) Define a function all_strings(alphabet, size) that generates all strings of length size or
# smaller using the alphabet that is provided. It should start with the empty string, then strings of length 1, etc.
# Call it for these inputs:
def q8():
    print("Q8 - All strings")
    all_strings(['a'], 10)  # should produce 11 strings
    all_strings(['a', 'b', 'c'], 3)  # should produce (3^4 - 1)/2 = 40 strings


def all_strings(alphabet, size):
    words = [""]
    newlist = [""]
    for i in range(size):
        newlist = [word + letter for letter in alphabet for word in newlist]
        words.append(newlist)
    print("All words from the alphabet", alphabet, "is", words)


def do_question(q):
    print("Question ", q.__name__)
    q()
    print()


def main():
    for q in [q1, q2, q4, q8, q5]:
        do_question(q)


if __name__ == '__main__':
    main()
