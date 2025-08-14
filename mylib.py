import numpy as np
import matplotlib.pyplot as plt

class MyComplex:
    def __init__(self, real, imag=0.0):
        self.r = real
        self.i = imag

    def display_cmplx(self):
        print(f"{self.r} + {self.i}j")

    def add_cmplx(self, c1, c2):
        self.r = c1.r + c2.r
        self.i = c1.i + c2.i
        return MyComplex(self.r, self.i)

    def sub_cmplx(self, c1, c2):
        self.r = c1.r - c2.r
        self.i = c1.i - c2.i
        return MyComplex(self.r, self.i)

    def mul_cmplx(self, c1, c2):
        self.r = c1.r * c2.r - c1.i * c2.i
        self.i = c1.i * c2.r + c1.r * c2.i
        return MyComplex(self.r, self.i)

    def mod_cmplx(self):
        return np.sqrt(self.r**2 + self.i**2)
class LCG:
    def __init__(self, a=1103515245, c=12345, m=32768, seed=1):
        """
        Linear Congruential Generator:
        X_{n+1} = (a * X_n + c) mod m

        Parameters:
            a, c, m : LCG parameters
            seed : initial seed value
        """
        self.a = a
        self.c = c
        self.m = m
        self.state = seed

    def next(self):
        """Generate the next random number (integer)."""
        self.state = (self.a * self.state + self.c) % self.m
        return self.state

    def next_float(self):
        """Generate the next random number as a float in [0, 1)."""
        return self.next() / self.m

    def generate_floats(self, n):
        """Generate a NumPy array of n floats in [0, 1)."""
        return np.array([self.next_float() for _ in range(n)])
