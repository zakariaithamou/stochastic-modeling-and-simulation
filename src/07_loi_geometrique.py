import random
import math
import numpy as np
import matplotlib.pyplot as plt

def geom(p):
    k = 1
    while Bernoulli(p) == 0:
        k = k + 1
    return k

# Exemple :
x = np.random.geometric(0.3)
print(x)

# Illustration de la loi des grands nombres
p = 0.3
N = 10000 # nombre de simulations

# Simulation des variables aléatoires géométriques
X = np.random.geometric(p, size=N)

# Moyenne empirique
moyenne_empirique = np.mean(X)
print("Moyenne empirique:", moyenne_empirique)
print("Espérance théorique:", 1 / p)

# Définition de la fonction geoinv:
def geoinv(p):
    return math.ceil(math.log(1 - random.random()) / math.log(1 - p))

p = 0.25
N = 10000

# Simulation
X = [geoinv(p) for _ in range(N)]

# comparaison
moyenne_empirique = np.mean(X)
esperance_theorique = 1 / p

print("Moyenne empirique:", moyenne_empirique) # Moyenne empirique: 4.0079
print("Espérance théorique:", esperance_theorique) # Espérance théorique: 4.0

# Tracé du diagramme en bâtons
valeurs, effectifs = np.unique(X, return_counts=True)
plt.bar(valeurs, effectifs / N, color='blue', alpha=0.7, label='Simulation')
plt.xlabel("Valeurs de X")
plt.ylabel("Fréquences")
plt.title(f"Loi géométrique simulée (p={p})")
plt.legend()
plt.show()