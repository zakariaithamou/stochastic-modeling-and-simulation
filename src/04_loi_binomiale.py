import random
import numpy as np
import math
import matplotlib.pyplot as plt

def Bernoulli(p):
    r = random.random()
    if r < p:
        return 1
    else:
        return 0

def binomiale(n, p):
    S = 0
    for i in range(n):
        S = S + Bernoulli(p)
    return S

#Étude de la loi B(40, 0.3)
N = 1000
n = 40
p = 0.3

# Valeurs observées (résultat de la simulation)
Obs = []
for k in range(N):
    Obs = Obs + [binomiale(n, p)]

# Tableau des effectifs des observations
cl = np.linspace(0, n, n + 1)
effectif = calcEffectif(cl, Obs)

# Tableau de la distribution de probabilité (valeurs théoriques)
P = np.zeros(n + 1)
for k in range(n + 1):
    comb = math.comb(n, k)
    P[k] = comb * (p ** k) * ((1 - p) ** (n - k))

#Tracé des deux diagrammes en bâtons
absc = np.linspace(0, n, n + 1)
# Diagramme de la distribution théorique
plt.bar(absc, P, color='r', width=0.4)
# Diagramme des fréquences observées
plt.bar(absc + 0.5, effectif / N, color='b', width=0.4)
plt.xlabel("Valeurs de k")
plt.ylabel("Probabilités / Fréquences")
plt.legend(["Loi binomiale théorique", "Simulation"])
plt.show()