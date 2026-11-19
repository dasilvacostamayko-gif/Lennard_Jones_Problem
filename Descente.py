


import numpy as np
import numpy.random as rnd
import matplotlib.pyplot as plt


#Condition d'Armijo
def armijo(alpha_0,x,f,f_x,grad_x,d_x,c,beta): 
    test = True
    alpha = alpha_0
    while test: 
        x_n = x+alpha*d_x;
        if (f(x_n)<=f_x+c*alpha*beta*np.dot(grad_x,d_x)):
            test = False
        else:
            alpha = alpha*0.1
    return alpha

def Descente(f, grad, x0, iterations, c=0.1,beta=10e-4):   
    x = x0
    grad_x = grad(x)
    d = -grad_x
    f_x = f(x)
    alpha_0 = 1/np.linalg.norm(d)
    h = armijo(alpha_0,x,f,f_x,grad_x,d,c,beta)
    for i in range(iterations):
        x = x + h*d
        grad_x = grad(x)
        f_x = f(x)
        d = -grad_x
        alpha_0 = 1/np.linalg.norm(d)
        h = armijo(alpha_0,x,f,f_x,grad_x,d,c,beta)   
    return x

def V(r):
    return r ** -12 - 2 * r ** - 6 # Potentielle entre deux atomes

def DV(r):
    return 12 * r ** -7 - 12 * r ** -13 #Derivée de V


def J(u):
    N = len(u)//3 # Nombre d'atomes
    u = u.reshape(N,3) #transforme le vecteur u a 3*N colonne en un vecteur de N lignes et 3 colonnes
    E = 0 #Energie totale
    for i in range(N):
        for j in range(N):
            if(i<j):
              r_ij = np.linalg.norm(u[i] - u[j])
              E += V(r_ij)

    return E

def grad_J(u):
    N = len(u) // 3
    X = u.reshape((N, 3))  # positions des N particules
    grad = np.zeros((N, 3))  # Gradient 

    for i in range(N):
        for j in range(i + 1, N):  # on parcourt chaque paire (i < j)
            R = X[i] - X[j]      # vecteur de j vers i
            r = np.linalg.norm(R) # Norme de la différence entre chaque vecteur
            if r == 0: #Si les vecteurs sont trop proches l'ordinateur peut retourner une distance nulle
                continue  # évite division par zéro
            f = DV(r)           # force scalaire selon la distance
            force = (f / r) * R  # vecteur force
            grad[i] += force
            grad[j] -= force       # action-réaction
    return grad.flatten()  # retourne un vecteur plat de taille 3N

N = 13 # Nombre d'atomes en intéraction
x0 = rnd.random(3*N) # Génération d'un vecteur aléatoire
iterations = 10000 #Nombre d'itérations
result = Descente(J, grad_J, x0, iterations)
print("Valeur optimale : ",J(result))
print("Vecteur optimale : ",result)
#Affichage
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
result = result.reshape(N,3)
for i in range(len(result)):
    for j in range(i+1, len(result)):
            ax.plot([result[i, 0], result[j, 0]], 
                    [result[i, 1], result[j, 1]], 
                    [result[i, 2], result[j, 2]], color='b')

ax.scatter(result[:, 0], result[:, 1], result[:, 2], color='k')

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.title("Configuration la plus optimale entre les particules")
plt.show()