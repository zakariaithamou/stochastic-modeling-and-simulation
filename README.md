# Discrete Random-Variable Simulation

Python exercises for simulating and studying discrete random variables. The
examples are based on the accompanying stochastic-modeling project report and
cover random-number generation, probability distributions, empirical
frequencies, and visual comparisons.

## Project contents

```text
.
├── src/
│   ├── 01_generateur_random.py       # Pseudo-random number generation
│   ├── 02_diagramme_batons.py        # Bar chart and frequency-count helpers
│   ├── 03_loi_uniforme_discrete.py   # Discrete uniform distribution
│   ├── 04_loi_binomiale.py           # Bernoulli and binomial distributions
│   ├── 05_fonction_repartition.py    # Discrete cumulative distribution function
│   ├── 06_loi_discrete_quelconque.py # Cumulative probabilities and inverse sampling
│   ├── 07_loi_geometrique.py         # Geometric distribution and inversion
│   └── 08_approximation_poisson.py   # Binomial/Poisson comparison and simulation
├── Projet 1 - Simulation de VA Discrètes.pdf
├── Rapport_Simulation_VA_Discretes_AITHAMOU.pdf.pdf
└── README.md
```

Each numbered Python file is an exercise script rather than part of an installed
package. The scripts print sample results and, where applicable, display charts.

## Topics covered

- Python's pseudo-random number generator and seeding.
- Counting observations and drawing bar charts.
- Discrete uniform, Bernoulli, binomial, and geometric random variables.
- The cumulative distribution function and inverse-transform sampling.
- The rare-event approximation of a binomial distribution by a Poisson
  distribution.
- Comparison of theoretical probabilities with simulated results.

## Requirements

Use Python with `numpy`, `matplotlib`, and `scipy` installed. Install the
libraries with:

```powershell
python -m pip install numpy matplotlib scipy
```

## Running the examples

Run a script from the project root. For example:

```powershell
python .\src\01_generateur_random.py
python .\src\02_diagramme_batons.py
python .\src\05_fonction_repartition.py
python .\src\06_loi_discrete_quelconque.py
python .\src\07_loi_geometrique.py
python .\src\08_approximation_poisson.py
```

The uniform and binomial examples can be run with:

```powershell
python .\src\03_loi_uniforme_discrete.py
python .\src\04_loi_binomiale.py
```
