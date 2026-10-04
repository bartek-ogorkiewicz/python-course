import math
import random


def estimate_pi(n, k):
    inside = 0
    for i in range(1, n + 1):
        x = random.random()
        y = random.random()
        if x * x + y * y <= 1:
            inside += 1
        if i % k == 0 and i < n:
            print(f"{i}: {4 * inside / i}")
    return 4 * inside / n


n = int(input("Podaj liczbę iteracji n: "))
k = int(input("Podaj liczbę kroków k: "))

pi_est = estimate_pi(n, k)
print(f"Przybliżenie dla n = {n}: {pi_est}")
print(f"math.pi: {math.pi}")
print(f"Różnica: {abs(pi_est - math.pi)}")
