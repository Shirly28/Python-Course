from math import gcd

class Fraction:
    def __init__(self, d, n=None):
        if n is None:
            self.numerator = 1
            self.denominator = d
        else:
            self.numerator = d
            self.denominator = n

        if self.denominator == 0:
            raise ValueError("Denominator cannot be zero")

        self._simplify()

    def _simplify(self):
        g = gcd(self.numerator, self.denominator)
        self.numerator //= g
        self.denominator //= g

        if self.denominator < 0:
            self.denominator *= -1
            self.numerator *= -1

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

f1 = Fraction(4, 8)
print(f1)  

f2 = Fraction(3)
print(f2) 

