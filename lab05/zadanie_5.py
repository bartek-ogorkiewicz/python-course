import math


class Ułamek:
    def __init__(self, licznik, mianownik):

        assert mianownik != 0, "Pamiętaj cholero, nie dziel przez zero!"

        if mianownik < 0:
            mianownik = -mianownik
            licznik = -licznik

        d = math.gcd(licznik, mianownik)
        licznik = licznik // d
        mianownik = mianownik // d

        self._licznik = licznik
        self._mianownik = mianownik

    def __str__(self):
        return f"{self.licznik}/{self.mianownik}"

    def __repr__(self):
        return str(self)

    def __eq__(self, other):
        return self.licznik * other.mianownik == other.licznik * self.mianownik

    def __lt__(self, other):
        return self.licznik * other.mianownik < other.licznik * self.mianownik

    def __le__(self, other):
        return self.licznik * other.mianownik <= other.licznik * self.mianownik

    def __gt__(self, other):
        return self.licznik * other.mianownik > other.licznik * self.mianownik

    def __ge__(self, other):
        return self.licznik * other.mianownik >= other.licznik * self.mianownik

    def __add__(self, other):
        a, b = self.licznik, self.mianownik
        c, d = other.licznik, other.mianownik

        nowy_licznik = a * d + c * b
        nowy_mianownik = b * d

        return Ułamek(nowy_licznik, nowy_mianownik)

    def __sub__(self, other):
        a, b = self.licznik, self.mianownik
        c, d = other.licznik, other.mianownik

        nowy_licznik = a * d - c * b
        nowy_mianownik = b * d

        return Ułamek(nowy_licznik, nowy_mianownik)

    def __mul__(self, other):
        a, b = self.licznik, self.mianownik
        c, d = other.licznik, other.mianownik

        nowy_licznik = a * c
        nowy_mianownik = b * d

        return Ułamek(nowy_licznik, nowy_mianownik)

    def __truediv__(self, other):
        a, b = self.licznik, self.mianownik
        c, d = other.licznik, other.mianownik

        nowy_licznik = a * d
        nowy_mianownik = b * c

        return Ułamek(nowy_licznik, nowy_mianownik)

    @property
    def licznik(self):
        return self._licznik

    @property
    def mianownik(self):
        return self._mianownik


x, y = Ułamek(6, 8), Ułamek(5, -6)
print(f"{x=}, {y=}")
print(f"{x + y = }, {x - y = }, {x * y = }, {x / y = }")
print(f"{x == y = }, {x != y = }, {x < y = }, {x <= y = }, {x > y = }, {x >= y = }")
z = Ułamek(0, -5)
print(f"{z=}, {x - x = }, {x * z = }, {x + z == x = }")

try:
    Ułamek(1, 0)
except AssertionError as e:
    print("Ułamek(1, 0):", e)

try:
    x / z
except AssertionError as e:
    print("x / z:", e)
