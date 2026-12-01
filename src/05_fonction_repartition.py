import numpy as np
import matplotlib.pyplot as plt

# Définition des points de saut et des valeurs cumulées
x_sauts = [0, 1, 2, 3, 4, 5]
y_valeurs = [1/6, 2/6, 3/6, 4/6, 5/6, 1.0]
fig, ax = plt.subplots(figsize=(10, 6))

# Palier initial pour x < 0
ax.hlines(y=0, xmin=-1.5, xmax=0, color='red', linewidth=3)

# Paliers intermédiaires et finaux
for i in range(len(y_valeurs)):
    x_start = i if i <= 5 else 5
    x_end = i + 1 if i < 5 else 6.5
    y_current = y_valeurs[i]
    ax.hlines(y=y_current, xmin=x_start, xmax=x_end, color='red', linewidth=3)
    if x_end <= 5:
        ax.text(x_end, y_current, '[', color='red', fontsize=20, ha='center', va='center', fontweight='bold')

# Lignes pointillées pour rappels
for x in x_sauts:
    y_haut = (x + 1) / 6
    ax.vlines(x=x, ymin=0, ymax=y_haut, colors='gray', linestyles='dashed', linewidth=1)
ax.hlines(1, xmin=0, xmax=5, colors='gray', linestyles='dashed', linewidth=1)

# Axes et flèches
ax.axvline(0, color='black', linewidth=2)
ax.annotate('', xy=(7, 0), xytext=(-1.5, 0), arrowprops=dict(arrowstyle="->", color='black'))
ax.set_xticks([0, 1, 2, 3, 4, 5])
ax.set_yticks([0, 1/6, 2/6, 3/6, 4/6, 5/6, 1])
ax.set_yticklabels(['0', '1/6', '2/6', '3/6', '4/6', '5/6', '1'])

# Nettoyage du graphique
for spine in ['top', 'right', 'left', 'bottom']:
    ax.spines[spine].set_visible(False)

plt.title(r'Fonction de répartition $F_X(x) = P(X \leq x)$ (continue à droite)', fontsize=14)
plt.xlim(-1.5, 7)
plt.ylim(-0.05, 1.1)
plt.grid(False)
plt.show()