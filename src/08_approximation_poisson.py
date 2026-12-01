import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom, poisson
import random

n = 100
p = 0.05
lambda_ = n * p
k = np.arange(0, 8)

# Probabilités théoriques
binom_pmf = binom.pmf(k, n, p)
print(binom_pmf)

poisson_pmf = poisson.pmf(k, lambda_)
print(poisson_pmf)

# Tracé du diagramme en bâtons
plt.bar(k - 0.2, binom_pmf, width=0.4, label="Binomiale B(100,0.05)")
plt.bar(k + 0.2, poisson_pmf, width=0.4, label="Poisson λ=5")
plt.xlabel("k")
plt.ylabel("Probabilité")
plt.title("Approximation de la loi de Poisson par la loi binomiale")
plt.legend()
plt.show()

def poissonRare(lam, n):
    pn = lam / n
    X = 0
    for _ in range(n):
        X += 1 if random.random() < pn else 0
    return X

# Exemple d'utilisation
lam = 5
n = 10
simulation = [poissonRare(lam, n) for _ in range(10)]
print(simulation)

# Diagramme:
valeurs, effectifs = np.unique(simulation, return_counts=True)
plt.bar(valeurs, effectifs / 10000, color='blue', alpha=0.7)
plt.xlabel("Valeurs de X")
plt.ylabel("Fréquences")
plt.title(f"Simulation d'une loi de Poisson approximée (λ={lam})")
plt.show()