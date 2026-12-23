## Lennard-Jones Energy Minimization

The Lennard-Jones optimization problem consists of determining the spatial configuration of \(N\) interacting atoms that minimizes their total potential energy.

For systems consisting of two, three, or four atoms, the optimal configurations can be determined analytically. However, when \(N > 4\), the optimization problem becomes significantly more challenging due to the non-convex nature of the energy function and the presence of multiple local minima.

The objective of this project is to numerically determine low-energy atomic configurations using two optimization methods:

- **Gradient Descent with Armijo Backtracking Line Search**
- **Simulated Annealing**

This project aims to compare deterministic and stochastic optimization approaches in terms of convergence, computational efficiency, and their ability to find low-energy configurations.

## Function to optimize

We consider $X_1,X_2,X_3,...,X_N \in \mathbb{R^{3}}$ atoms placed on a 3D space. There potential interaction can be model by:


$$
LJ_N(X_1,\ldots,X_N)
=\sum_{1\leq i<j\leq N} V(\|X_i-X_j\|)
$$

where
$$
V(r)=\frac{1}{r^{12}}-\frac{2}{r^6}
$$


## Optimal Atomic Configurations

| Three Atoms | Four Atoms |
| :---: | :---: |
| <img src="three_atoms.png" width="350"> | <img src="four_atoms.png" width="350"> |
| Equilateral triangle | Regular tetrahedron |


