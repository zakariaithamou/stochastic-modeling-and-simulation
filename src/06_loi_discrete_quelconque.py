import numpy as np
import random
import matplotlib.pyplot as plt

def sommeCumulee(p):
    # Calcule les probabilités cumulées r_k à partir des p_k.
    r = []
    cumul = 0
    for pk in p:
        cumul += pk
        r.append(cumul)
    return r

# Exemple d'utilisation:
p = [0.1, 0.2, 0.3, 0.15, 0.25]
r = sommeCumulee(p)
print(r) # Affiche [0.1, 0.3, 0.6, 0.75, 1.0]

# Liste des probabilités
P = [0.1, 0.2, 0.3, 0.15, 0.25]
# Calcul des probabilités cumulées avec np.cumsum
R = np.cumsum(P)
print(R) # Affiche: [0.1 0.3 0.6 0.75 1.0]

def discrete_Q(P, X):
    # Calcul des probabilités cumulées
    R = np.cumsum(P)
    # Tirage uniforme
    U = random.random()
    # Cherche la classe k telle que R[k-1] <= U < R[k]
    for k, r in enumerate(R):
        if U < r:
            return X[k]

# Exemple d'utilisation
P = [0.1, 0.2, 0.3, 0.15, 0.25]
X = [1, 2, 3, 4, 5]
valeur_simulee = discrete_Q(P, X)
print("Valeur simulée:", valeur_simulee)

# 2). Simulation et diagramme en bâtons
P = [0.3, 0.2, 0.4, 0.1]
X = [1, 2, 4, 5]
N = 1000

simulations = [discrete_Q(P, X) for _ in range(N)]
effectifs = [simulations.count(x) for x in X]

plt.bar(X, effectifs, color='blue', width=0.5)
plt.xlabel("Valeurs de X")
plt.ylabel("Effectifs")
plt.title("Histogramme de 1000 simulations d'une v.a.r. discrète")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()