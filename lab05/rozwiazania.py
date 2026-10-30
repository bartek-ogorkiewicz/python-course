# Rozwiązania ćwiczeń 1–5 do lab_oop_python.ipynb
# Zaglądaj tu dopiero, jak naprawdę utkniesz. Rozwiązania Ułamka celowo nie ma.

# ===================================================== Ćwiczenie 1
class Osoba:
    def __init__(self, imię, nazwisko):
        self.imię = imię
        self.nazwisko = nazwisko

    def przedstaw_się(self):
        return f"{self.imię} {self.nazwisko}"


# ===================================================== Ćwiczenie 2
class Osoba:
    def __init__(self, imię, nazwisko):
        self.imię = imię
        self.nazwisko = nazwisko

    def przedstaw_się(self):
        return f"{self.imię} {self.nazwisko}"

    def __str__(self):
        return self.przedstaw_się()

    def __repr__(self):
        return f"Osoba({self.imię!r}, {self.nazwisko!r})"


# ===================================================== Ćwiczenie 3
class Osoba:
    def __init__(self, imię, nazwisko):
        self.imię = imię
        self.nazwisko = nazwisko

    def przedstaw_się(self):
        return f"{self.imię} {self.nazwisko}"

    def __str__(self):
        return self.przedstaw_się()

    def __repr__(self):
        return f"Osoba({self.imię!r}, {self.nazwisko!r})"

    def _klucz(self):
        return (self.nazwisko, self.imię)  # najpierw nazwisko, potem imię

    def __eq__(self, other):
        if not isinstance(other, Osoba):
            return NotImplemented
        return self._klucz() == other._klucz()

    def __lt__(self, other):
        if not isinstance(other, Osoba):
            return NotImplemented
        return self._klucz() < other._klucz()

    def __le__(self, other):
        if not isinstance(other, Osoba):
            return NotImplemented
        return self._klucz() <= other._klucz()

    def __gt__(self, other):
        if not isinstance(other, Osoba):
            return NotImplemented
        return self._klucz() > other._klucz()

    def __ge__(self, other):
        if not isinstance(other, Osoba):
            return NotImplemented
        return self._klucz() >= other._klucz()


# ===================================================== Ćwiczenie 4
class Student(Osoba):
    def __init__(self, imię, nazwisko, nr_albumu):
        super().__init__(imię, nazwisko)
        self.nr_albumu = nr_albumu

    def __str__(self):
        return f"{self.przedstaw_się()} (nr albumu {self.nr_albumu})"

    def __repr__(self):
        return f"Student({self.imię!r}, {self.nazwisko!r}, {self.nr_albumu!r})"


# ===================================================== Ćwiczenie 5
class Prostokąt:
    def __init__(self, szerokość, wysokość):
        self.szerokość = szerokość  # przez setter -> walidacja
        self.wysokość = wysokość

    @property
    def szerokość(self):
        return self._szerokość

    @szerokość.setter
    def szerokość(self, wartość):
        if wartość <= 0:
            raise ValueError(f"szerokość musi być > 0, a jest {wartość}")
        self._szerokość = wartość

    @property
    def wysokość(self):
        return self._wysokość

    @wysokość.setter
    def wysokość(self, wartość):
        if wartość <= 0:
            raise ValueError(f"wysokość musi być > 0, a jest {wartość}")
        self._wysokość = wartość

    @property
    def pole(self):
        return self._szerokość * self._wysokość

    @property
    def obwód(self):
        return 2 * (self._szerokość + self._wysokość)
