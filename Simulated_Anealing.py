import numpy as np
import math
import matplotlib.pyplot as plt


# INITIALIZATION
N = 3  # Number of particles
T0 = 1  # Initial temperature
alpha = 0.9  # Cooling factor
it = 20000  # Number of iterations
X0 = np.random.rand(N * 3)  # Random initial particle positions
R = 0.2  # Initial perturbation amplitude


# 3D particle configuration visualization
def draw_polygon_3d(X, Y, Z, ax):

    # Combine coordinates into an array of 3D points
    points = np.array([X, Y, Z]).T

    # Connect each pair of particles
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            ax.plot(
                [points[i, 0], points[j, 0]],
                [points[i, 1], points[j, 1]],
                [points[i, 2], points[j, 2]],
                color='b'
            )

    # Display particle positions
    ax.scatter(
        points[:, 0],
        points[:, 1],
        points[:, 2],
        color='r',
        s=50
    )

    # Set axis labels
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')


# Lennard-Jones potential function
def V(r):
    if r == 0:
        return np.inf

    return (1 / r**12) - (1 / r**6)


# Total potential energy function
def energy(u):

    N = len(u) // 3  # Number of particles

    # Reshape the vector into an N x 3 array
    u = u.reshape(N, 3)

    E = 0  # Total energy

    for i in range(N):
        for j in range(i + 1, N):
            r_ij = np.linalg.norm(u[i] - u[j])
            E += V(r_ij)

    return E


# Generate a random perturbation within a hypercube centered at X
def perturbation(X, R):

    N = X.shape[0]
    perturb = np.random.uniform(-R, R, size=N)

    return X + perturb


# Simulated annealing for Lennard-Jones energy minimization
def simulated_annealing_lennard_jones(R, N, T0, alpha, it, X0):

    # Initialize the current configuration
    X = X0.copy()
    T = T0

    # Initialize the current and best energies
    E_current = energy(X)
    E_best = E_current

    # Initialize the best configuration
    X_best = X.copy()

    # Store energy values throughout the optimization process
    best_energy_history = [E_best]
    current_energy_history = [E_current]

    for i in range(it):

        # Propose a new configuration
        Y = perturbation(X, R)

        # Compute the energy of the proposed configuration
        E_Y = energy(Y)

        # Compute the energy difference
        delta_E = E_Y - E_current

        # Metropolis acceptance criterion
        if delta_E <= 0 or np.random.rand() < math.exp(-delta_E / T):

            # Accept the proposed configuration
            X = Y
            E_current = E_Y

            # Update the best configuration
            if E_current < E_best:
                E_best = E_current
                X_best = X.copy()

        # Store energy values
        best_energy_history.append(E_best)
        current_energy_history.append(E_current)

        # Cooling schedule
        if (i + 1) % 1000 == 0:
            T *= alpha
            R *= alpha

    return E_best, X_best, best_energy_history, current_energy_history


# Run the simulated annealing algorithm
E_min, X_min, best_energies, current_energies = (
    simulated_annealing_lennard_jones(R, N, T0, alpha, it, X0)
)

# Reshape the optimized configuration
X_min = X_min.reshape(N, 3)

# Display optimization results
print(f"Lowest energy obtained: {E_min}")
print("Optimized particle configuration:")
print(X_min)


# RESULTS VISUALIZATION
fig = plt.figure(figsize=(8, 10))


# Energy evolution
ax1 = fig.add_subplot(211)

ax1.plot(
    current_energies,
    label="Current energy",
    color="steelblue",
    alpha=0.6
)

ax1.plot(
    best_energies,
    label="Best energy",
    color="red",
    linewidth=2
)

ax1.set_title("Energy Evolution During Simulated Annealing")
ax1.set_xlabel("Iteration")
ax1.set_ylabel("Potential energy")
ax1.legend()
ax1.grid(alpha=0.3)


# Optimized particle configuration
ax2 = fig.add_subplot(212, projection='3d')

ax2.set_title("Optimized Particle Configuration")

X = X_min[:, 0]
Y = X_min[:, 1]
Z = X_min[:, 2]

draw_polygon_3d(X, Y, Z, ax2)

plt.tight_layout()
plt.show()
