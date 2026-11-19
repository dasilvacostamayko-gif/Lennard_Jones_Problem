
import numpy as np
import math
import matplotlib.pyplot as plt

# INITIALISATION
N = 3# Nombre de particules
T0 = 1  # Paramètre
alpha = 0.9  # Paramètre 
it = 20000  # Nombre d'itérations
X0 = np.random.rand(N*3)  # Position aléatoire des particules dans l'espace
fig = plt.figure(figsize=plt.figaspect(2.))
R = 0.2
#Polygone
def dessiner_polygone_3d(X, Y, Z):
    # Combiner X, Y, Z en une matrice de points 3D
    points = np.array([X, Y, Z]).T  # Transposé pour obtenir la bonne forme (N, 3)
    
    
    # Relier chaque point à tous les autres (graphe complet)
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            ax.plot([points[i, 0], points[j, 0]], 
                    [points[i, 1], points[j, 1]], 
                    [points[i, 2], points[j, 2]], color='b')

    # Affichage des points
    ax.scatter(points[:, 0], points[:, 1], points[:, 2], color='r', s=50)
    
    # Ajouter des labels aux axes
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')

    return True

# Fonction de potentiel de Lennard-Jones
def V(r):
    return (1/r**12) - (1/r**6)

# Fonction pour calculer l'énergie totale
def Energie(u):
    N = len(u)//3 # Nombre d'atomes
    u = u.reshape(N,3) #transforme le vecteur u a 3*N colonne en un vecteur de N lignes et 3 colonnes
    E = 0 #Energie totale
    for i in range(N):
        for j in range(N):
            if(i<j):
              r_ij = np.linalg.norm(u[i] - u[j])
              E += V(r_ij)

    return E

# Fonction qui prend un vecteur X dans la boule de centre X et de rayon R du vecteur X entrée
def perturbation(X, R):
    N = X.shape[0]
    perturb = np.random.uniform(-R, R, size=(N))
    X += perturb
    return X

# Recuit simulé pour minimiser l'énergie
def recuit_simule_lennard_jones(R, N, T0, alpha, it, X0):
    X = X0.copy()  # Initialisation du vecteur de départ
    T = T0  # constante T initiale
    E1 = Energie(X0)  # Énergie initiale
    X1 = X0.copy()  # Meilleure configuration trouvée
    energies_list = [E1]  # Liste pour visualiser l'évolution de l'énergie selon  la configuration

    for i in range(it):
        # Proposer une nouvelle configuration
        Y = perturbation(X0, R)  # Perturber les positions
        
        # Calcul de l'énergie de la nouvelle configuration
        E_Y = Energie(Y)
        delta_E = E_Y - E1  # Changement d'énergie
        
        # épreuve d'acceptation
        if delta_E < 0 or 0.5 < math.exp(-delta_E / T):
            X = Y  # Accepter la nouvelle configuration
            if E_Y < E1:
                E1 = E_Y  # Mettre à jour la meilleure énergie
                X1 = X.copy()  # Mettre à jour la meilleure configuration
        
        # Changement des paramètres
        if i%1000==0:
            T *= alpha  # Diminuer la constante T
            R *= alpha
            # Sauvegarder l'énergie pour la visualisation
            energies_list.append(E1)

    return E1,X1,energies_list

# Lancer le recuit simulé
E_min,X_min,energies = recuit_simule_lennard_jones(R, N, T0, alpha, it, X0)
X_min = X_min.reshape(N,3)
# Afficher la meilleure énergie obtenue
print(f"Meilleure énergie obtenue : {E_min}")
#Affichage de l'évolution de l'énergie à chaque itération
ax = fig.add_subplot(211, title="Evolution de l'énergie à chaque itération")
plt.plot(np.linspace(0,len(energies),len(energies)), energies)

#Visualisation de la configuration finale des particules
ax = fig.add_subplot(212,projection='3d', title="Configuration optimale des particules")
X = X_min[:,0]
Y = X_min[:,1]
Z = X_min[:,2]
dessiner_polygone_3d(X, Y, Z)
plt.xlabel("x")
plt.ylabel("y")
plt.show()
