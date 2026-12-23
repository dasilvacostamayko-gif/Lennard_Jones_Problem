## Lennard-Jones Energy Minimization

The Lennard-Jones optimization problem consists of determining the spatial configuration of \(N\) interacting atoms that minimizes their total potential energy.

For systems consisting of two, three, or four atoms, the optimal configurations can be determined analytically. However, when \(N > 4\), the optimization problem becomes significantly more challenging due to the non-convex nature of the energy function and the presence of multiple local minima.

The objective of this project is to numerically determine low-energy atomic configurations using two optimization methods:

- **Gradient Descent with Armijo Backtracking Line Search**
- **Simulated Annealing**

This project aims to compare deterministic and stochastic optimization approaches in terms of convergence, computational efficiency, and their ability to find low-energy configurations.

## Function to optimize

We consider a system of $N$ atoms whose positions are
represented by $X_1, X_2, \ldots, X_N \in \mathbb{R}^3$.

The pairwise interaction between two atoms is modeled
by the normalized Lennard-Jones potential:

$$
V(r)=\frac{1}{r^{12}}-\frac{2}{r^6}
$$

where $r$ denotes the Euclidean distance between two atoms.

The total potential energy of the system is therefore given by:

$$
LJ_N(X_1,\ldots,X_N)
=\sum_{1\leq i<j\leq N} V(\|X_i-X_j\|)
$$

The objective is to find the spatial configuration that
minimizes the total potential energy of the system.


## Optimal Atomic Configurations

| Three Atoms | Four Atoms |
| :---: | :---: |
| <img src="three_atoms.png" width="350"> | <img src="four_atoms.png" width="350"> |
| Equilateral triangle | Regular tetrahedron |


