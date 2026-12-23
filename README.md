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

```math
V(r)=\frac{1}{r^{12}}-\frac{2}{r^6}
```

where $r$ denotes the Euclidean distance between two atoms.

The total potential energy of the system is given by:

```math
LJ_N(X_1,\ldots,X_N)
=\sum_{1\leq i\lt j\leq N} V(\lVert X_i-X_j\rVert)
```

### Case N = 2

We can tackles the case where N = 2, which corresponds to when we have two atoms interacting.

<img src="PotentialOfTwoAtoms.png" width="350"> 

To ensure a physically realistic model, we assume that
atoms, which are represented as points in three-dimensional
space, cannot occupy the same position.

We also assume that when the distance between two atoms
exceeds a certain threshold, their interaction becomes
negligible.

Therefore, we introduce two parameters:

- $r_{\min} \in \mathbb{R}_{+}^{*}$: the minimum allowed
  distance between two atoms.
- $r_{\max} \in \mathbb{R}_{+}^{*}$: the cutoff distance
  beyond which interactions are neglected.

 Throughout this study, we assume that $r \in (0,1]$.

For $N=2$, the theoretical optimal distance is $r=1$.
Indeed, the potential function is continuous and strictly
convex on $(0,1]$, which makes it easier to determine its
unique global minimum on this interval.

As mentioned earlier, when $N>4$, determining the global
minimum becomes increasingly challenging due to the
non-convex nature of the objective function and the
increasing complexity of atomic configurations.
 
### Optimal Atomic Configurations (N=3, N=4)


| Three Atoms | Four Atoms |
| :---: | :---: |
| <img src="three_atoms.png" width="350"> | <img src="four_atoms.png" width="350"> |
| Equilateral triangle | Regular tetrahedron |

## Gradient Descent Algorithm

**Input:** Initial point $X_0$, step size $\alpha > 0$,
tolerance $\varepsilon > 0$.

1. Initialize $k=0$.
2. While the stopping criterion is not satisfied, update:

```math
X_{k+1}=X_k-\alpha\nabla f(X_k)
```

3. Set $k \leftarrow k+1$ and repeat.

**Stopping criterion:**

```math
\lVert\nabla f(X_k)\rVert\leq\varepsilon
```

**Output:** $X_k$.

## Simulated Annealing Algorithm

**Input:** Initial point $X_0$, initial temperature $T_0$,
minimum temperature $T_{\min}$, cooling factor $0 \lt \alpha \lt 1$.

1. Initialize $X=X_0$ and $T=T_0$.
2. While $T \gt T_{\min}$:
   - Generate a random neighboring solution $Y$.
   - Compute the energy difference:

```math
\Delta E=f(Y)-f(X)
```

   - Accept the new solution with probability:

```math
P(X \to Y)=\min\left(1,\exp\left(-\frac{\Delta E}{T}\right)\right)
```

   - If accepted, set $X \leftarrow Y$.
   - Update the temperature:

```math
T \leftarrow \alpha T
```

3. Return the best solution encountered during the algorithm.

**Output:** $X_{\mathrm{best}}$.




