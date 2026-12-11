import numpy as np
import numpy.random as rnd
import matplotlib.pyplot as plt


# Armijo line search
def armijo(alpha_0, x, f, f_x, grad_x, d_x, c, beta):
    test = True
    alpha = alpha_0

    while test:
        x_n = x + alpha * d_x

        if f(x_n) <= f_x + c * alpha * beta * np.dot(grad_x, d_x):
            test = False
        else:
            alpha = alpha * 0.1

    return alpha


# Gradient descent with Armijo line search
def gradient_descent(f, grad, x0, iterations, c=0.1, beta=10e-4):
    x = x0
    grad_x = grad(x)
    d = -grad_x
    f_x = f(x)
    alpha_0 = 1 / np.linalg.norm(d)
    h = armijo(alpha_0, x, f, f_x, grad_x, d, c, beta)

    for i in range(iterations):
        x = x + h * d
        grad_x = grad(x)
        f_x = f(x)
        d = -grad_x
        alpha_0 = 1 / np.linalg.norm(d)
        h = armijo(alpha_0, x, f, f_x, grad_x, d, c, beta)

    return x


# Lennard-Jones potential between two atoms
def V(r):
    return r ** -12 - 2 * r ** -6


# Derivative of the Lennard-Jones potential
def DV(r):
    return 12 * r ** -7 - 12 * r ** -13


# Total potential energy
def J(u):
    N = len(u) // 3  # Number of atoms

    # Reshape the 3N-dimensional vector into an N x 3 array
    u = u.reshape(N, 3)

    E = 0  # Total energy

    for i in range(N):
        for j in range(N):
            if i < j:
                r_ij = np.linalg.norm(u[i] - u[j])
                E += V(r_ij)

    return E


# Gradient of the total potential energy
def grad_J(u):
    N = len(u) // 3

    X = u.reshape((N, 3))  # Positions of the N particles
    grad = np.zeros((N, 3))  # Gradient initialization

    for i in range(N):
        for j in range(i + 1, N):  # Iterate over each pair (i < j)

            R = X[i] - X[j]  # Displacement vector from particle j to i
            r = np.linalg.norm(R)  # Euclidean distance between particles

            # Avoid division by zero for coincident particles
            if r == 0:
                continue

            f = DV(r)  # Radial derivative of the potential
            gradient_contribution = (f / r) * R

            # Equal and opposite gradient contributions
            grad[i] += gradient_contribution
            grad[j] -= gradient_contribution

    return grad.flatten()  # Return a flattened vector of size 3N


# Simulation parameters
N = 13  # Number of interacting atoms
x0 = rnd.random(3 * N)  # Random initial configuration
iterations = 10000  # Number of iterations

# Energy minimization
result = gradient_descent(J, grad_J, x0, iterations)

print("Final potential energy:", J(result))
print("Optimized configuration:", result)


# 3D visualization
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

result = result.reshape(N, 3)

for i in range(len(result)):
    for j in range(i + 1, len(result)):
        ax.plot(
            [result[i, 0], result[j, 0]],
            [result[i, 1], result[j, 1]],
            [result[i, 2], result[j, 2]],
            color='b'
        )

ax.scatter(result[:, 0], result[:, 1], result[:, 2], color='k')

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

plt.title("Optimized Particle Configuration")
plt.show()
