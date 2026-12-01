import matplotlib.pyplot as plt

def position(L, elt):
    for i, val in enumerate(L):
        if val == elt:
            return i
    return -1 

def calcEffectif(cl, Obs):
    effectifs = [0] * len(cl)
    for x in Obs:
        idx = position(cl, x)
        if idx != -1:
            effectifs[idx] += 1
    return effectifs

# Exemple d'utilisation
cl = [2, 3, 5, 7, 10]
Obs = [2, 10, 7, 5, 2, 7, 5, 7, 2, 2]
effectifs = calcEffectif(cl, Obs)
print(effectifs) # [4, 0, 2, 3, 1]

# abscisses: Les valeurs des classes
absc = cl
# ordonnées : Les effectifs
ord = effectifs

plt.bar(absc, ord, color="purple")
plt.xlabel('Valeurs de X', fontweight='bold', color='blue')
plt.ylabel('Effectifs', fontweight='bold', color='blue')
plt.title('Diagramme en bâtons de la v.a.r. X', fontweight='bold', color='blue')
plt.show()