import random
import math
import matplotlib.pyplot as plt
import numpy as np

# Simulation d'une variable uniforme discrète sur {1,2,3,4,5}
X = random.randint(1, 5)
print(X) 

# Programme 1 : Simulation de la loi uniforme discrète sur {a,...,b}
def uniforme(a, b):
    return a + math.floor(random.random() * ((b - a) + 1))

# exemple :
print(uniforme(1, 20)) # 17

# Programme 02 & 03 : Étude de la loi uniforme discrète sur {1,..., n}
N = 1000 # 1000 simulations
n = 4 # loi uniforme sur {1,...,4}

# Valeurs observées (résultat de la simulation)
Obs = [uniforme(1, n) for k in range(N)]

# Tableau des effectifs des observations
cl = np.linspace(1, n, n)
effectif = calcEffectif(cl, Obs)

# Tableau de la distribution de probabilité (valeurs théoriques)
P = np.zeros(n)
for k in range(n):
    P[k] = 1 / n

# Tracé des deux diagrammes
absc = np.linspace(1, n, n) # positions des classes
effectif = np.array(effectif)
plt.bar(absc, P, color='r', width=0.2) # diagramme des fréquences théoriques
plt.bar(absc + 0.2, effectif / N, color='b', width=0.2) # diagramme des fréquences observées
plt.xlabel('Valeurs de X')
plt.ylabel('Fréquences')
plt.title('Comparaison: fréquence théorique vs fréquence observée')
plt.legend(['Théorique', 'Observée'])
plt.show()

# Adaptation sur {a,...,b}
N = 1000 # nombre de simulations
a = 2 # borne inférieure
b = 6 # borne supérieure
n = b - a + 1 # nombre de valeurs possibles

# Valeurs observées (résultat de la simulation)
Obs = [uniforme(a, b) for k in range(N)]

# Tableau des effectifs des observations
cl = np.linspace(a, b, n)
effectif = calcEffectif(cl, Obs)

# Tableau des probabilités théoriques
P = np.zeros(n)
for k in range(n):
    P[k] = 1 / n

# Tracé des diagrammes en bâtons
plt.bar(cl, P, color='r', width=0.2)
plt.bar(cl + 0.2, effectif / N, color='b', width=0.2)
plt.xlabel('Valeurs de X')
plt.ylabel('Fréquences')
plt.title('Loi uniforme discrète sur {a,...,b}')
plt.legend(['Théorique', 'Observée'])
plt.show()