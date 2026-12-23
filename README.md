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

## Gradient Descent

$$
V(\mathbf{x}_1,\ldots,\mathbf{x}_N)
=4\varepsilon\sum_{i=1}^{N-1}\sum_{j=i+1}^{N}
\left[
\left(\frac{\sigma}{r_{ij}}\right)^{12}
-\left(\frac{\sigma}{r_{ij}}\right)^6
\right]
$$


## Optimal Atomic Configurations

| Three Atoms | Four Atoms |
| :---: | :---: |
| <img src="three_atoms.png" width="350"> | <img src="four_atoms.png" width="350"> |
| Equilateral triangle | Regular tetrahedron |


