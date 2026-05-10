

#Projet : Pricing des produits derivées
#Nom1 : AGBOGBE KOSSI BERNARDO MAIMEUR
#Numero matricule (1) : 22313171

#Nom2 : MOHAMED AMINE IKSI
#Numero matricule (2) :22502697




#Ex01_Question2

import numpy as np               #bibliothèque pour calculs numériques
import matplotlib.pyplot as plt  # bibliothèque pour tracer des graphiques

# Definition de La  fonction
def Simul_X(n, m):
    U = np.random.rand(n)        #génère n variables uniformes sur [0,1]
    X = np.zeros(n, dtype=int)   #Tableau de taille n+1 (demarre de 0)

    mask = (U <= 2/m)            #tableau de booléens (True / False)
    X[mask] = 1                  #Tableau dont X=1 si mask=True

    k = np.sum(~mask)           #k = nombre de valeurs False restantes à remplir
    X[~mask] = np.random.randint(2, m+1, size=k) # loi uniformément dans {2,...,m}

    return X

# paramètres
n = 10000
m = 5

# simulation
X = Simul_X(n, m)

# histogramme empirique
plt.hist(X, bins=np.arange(0.5, m+1.5, 1), density=True,
         color="green", label="Empirique")

# loi théorique
proba = [2/m] + [(m-2)/(m*(m-1))]*(m-1)
x = np.arange(1, m+1)

plt.stem(x, proba, linefmt='r-', markerfmt='ro', basefmt="r",
         label="Théorique")

plt.title("Comparaison simulation vs loi théorique")
plt.legend() #Affiche la legende
plt.savefig("figure1.png")
plt.show()   #Affiche le graphique




#Ex01_Question_3

#Approximation de L'esperance de X : E(X)
import numpy as np

def SimulEsp_X(n, m): #Nouvelle fonction
    X = Simul_X(n, m)   # on génère n valeurs de X
    esp = np.mean(X)    # moyenne empirique
    return esp

print(SimulEsp_X(10000, 5))

# Convergence
n = 10000
m = 5

X = Simul_X(n, m)
S = np.cumsum(X)   # sommes cumulées
moy = S / np.arange(1, n+1)  # # moyennes cumulées

#Intervalle de confiance
def IC_X(X):
    n = len(X)                  # fonction qui prend un échantillon simulé

    S = np.cumsum(X)            # nombre total de simulations
    moy = S / np.arange(1, n+1) # moyennes cumulées

    var = (np.cumsum(X**2) / np.arange(1, n+1)) - moy**2  # estimation de la variance

    R = 1.96 * np.sqrt(var / np.arange(1, n+1))  #rayon de l’intervalle

    return moy, moy+R, moy-R  #renvoie la moyenne , bonne inferierieur et borne superieur
#Tracé
n = 10000
m = 5

X = Simul_X(n, m)
moy, upper, lower = IC_X(X)



print(moy)
print(upper)
print(lower)

plt.plot(moy, label="Moyenne empirique")
plt.plot(upper, 'r', label="IC supérieur")
plt.plot(lower, 'r', label="IC inférieur")

# vraie espérance
EX = SimulEsp_X(100000, m)
plt.axhline(EX, color='blue', label="E(X)")

plt.legend()
plt.title("Convergence Monte Carlo")
plt.show()


#............................................................................................................................
#............................................................................................................................
#............................................................................................................................

#Exercie _2
import numpy as np
import matplotlib.pyplot as plt

# Simulation par inversion de F
def simul_X(n):
    U = np.random.rand(n)          # n uniformes sur [0,1]
    X = np.zeros(n)                # tableau résultat

    mask = (U <= 0.5)              # séparation des deux cas

    # Cas 1 : u ≤ 1/2 → x ∈ [-1,0]
    X[mask] = -1 + np.sqrt(2 * U[mask])

    # Cas 2 : u > 1/2 → x ∈ [0,1]
    X[~mask] = 1 - np.sqrt(2 * (1 - U[~mask]))

    return X
#Partie Graphique
n = 10000
X = simul_X(n)   # simulation

# Histogramme (approximation densité)
plt.hist(X, bins=50, density=True, color="green", label="Empirique")

#Densité Théorique
x = np.linspace(-1, 1, 1000)

f = np.where(x <= 0, 1 + x, 1 - x)

plt.plot(x, f, 'r', label="Théorique")

plt.title("Comparaison simulation vs densité théorique")
plt.legend()
plt.show()
#Interpretation de ce que on observe
#On simule la variable aléatoire X par la méthode d’inversion.
#L’histogramme empirique obtenu est comparé à la densité théorique.
#On observe une bonne concordance entre les deux, ce qui valide la méthode de simulation.


3  #Partie Monte carlo
n = 10000

X = simul_X(n)   # on simule X
#On fait les moyennes cumulés
S = np.cumsum(X)   # sommes cumulées
moy = S / np.arange(1, n+1)   # moyennes cumulées
#Variance cumulées
var = (np.cumsum(X**2) / np.arange(1, n+1)) - moy**2
#intervalle de confiance
R = 1.96 * np.sqrt(var / np.arange(1, n+1))

upper = moy + R
lower = moy - R

#Graphique
plt.plot(moy, label="Moyenne empirique")
plt.plot(upper, 'r', label="IC supérieur")
plt.plot(lower, 'r', label="IC inférieur")

plt.axhline(0, color='blue', label="E(X)=0")

plt.legend()
plt.title("Convergence Monte Carlo vers E(X)=0")
plt.show()

#............................................................................................................................
#............................................................................................................................
#............................................................................................................................


#Exercice3
#Question1
import numpy as np
import matplotlib.pyplot as plt

# Fonction de simulation du minimum
def Simul_min(n, a, b):
    # 1) Générer deux suites de variables uniformes indépendantes
    U = np.random.rand(n)
    V = np.random.rand(n)

    # 2) Construire X et Y exponentielles (méthode d'inversion)
    X = -np.log(U) / a
    Y = -np.log(V) / b

    # 3) Calculer le minimum pour chaque simulation
    M = np.minimum(X, Y)

    return M
#Rest +graphiques
# Paramètres
n = 10000
a = 2
b = 3

# Simulation
M = Simul_min(n, a, b)

# Histogramme empirique (densité)
plt.hist(M, bins=50, density=True, color="green", label="Empirique")

# Densité théorique Exp(a+b)
x = np.linspace(0, np.max(M), 1000)
f = (a + b) * np.exp(-(a + b) * x)

plt.plot(x, f, 'r', label="Théorique Exp(a+b)")

# Affichage
plt.title("Simulation de M = min(X,Y)")
plt.legend()
plt.show()

#Exo.3_Question2
import numpy as np

# Fonction de simulation
def Simul_prob(n, a, b):
    # 1) Générer deux suites uniformes
    U = np.random.rand(n)
    V = np.random.rand(n)

    # 2) Construire X et Y exponentielles
    X = -np.log(U) / a
    Y = -np.log(V) / b

    # 3) Tester X <= Y
    indicatrice = (X <= Y)   # tableau de True / False

    # 4) Moyenne → estimation de la probabilité
    prob = np.mean(indicatrice)

    return prob
n = 100000
a = 2
b = 3

# Simulation
p_sim = Simul_prob(n, a, b)

# Théorique
p_theo = a / (a + b)

print("Probabilité simulée :", p_sim)
print("Probabilité théorique :", p_theo)

#............................................................................................................................
#............................................................................................................................
#............................................................................................................................
#Problème

#Question 3:
import numpy as np
import matplotlib.pyplot as plt

# Paramètres
T = 1           # horizon
N = 2000         # nombre de pas
dt = T / N      # pas de temps

r = 0.05        # taux
sigma = 0.2     # volatilité
S0 = 100        # valeur initiale

# 1) Simulation des accroissements du Brownien
dW = np.sqrt(dt) * np.random.randn(N)   # N incréments ~ N(0, dt)

# 2) Initialisation des trajectoires
S_exact = np.zeros(N+1)
S_euler = np.zeros(N+1)

S_exact[0] = S0
S_euler[0] = S0

# 3) Construction des trajectoires
for k in range(N):

    # Solution exacte
    S_exact[k+1] = S_exact[k] * np.exp((r - 0.5*sigma**2)*dt + sigma*dW[k])

    # Schéma d’Euler
    S_euler[k+1] = S_euler[k] * (1 + r*dt + sigma*dW[k])

# 4) Temps pour affichage
t = np.linspace(0, T, N+1)

# 5) Graphique
plt.plot(t, S_exact, label="Exacte", color='blue')
plt.plot(t, S_euler, label="Euler", color='red', linestyle='--')

plt.title("Comparaison trajectoires : Exacte vs Euler")
plt.xlabel("Temps")
plt.ylabel("S_t")
plt.legend()
plt.grid()
plt.show()


#Question4


import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# Paramètres du modèle
S0 = 100        # prix initial
K = 100         # strike
T = 1           # maturité
r = 0.05        # taux sans risque
sigma = 0.2     # volatilité

# Paramètres Monte Carlo
N = 200         # nombre de pas Euler
M = 10000       # nombre de trajectoires

dt = T / N      # pas de temps

# Tableau pour stocker les payoffs
payoff = np.zeros(M)


####Simulation des trajectoires Euler

# Boucle Monte Carlo
for i in range(M):

    # Initialisation de la trajectoire
    S = S0

    # Construction de la trajectoire Euler
    for k in range(N):

        # incrément brownien ~ N(0,dt)
        dW = np.sqrt(dt) * np.random.randn()

        # Schéma d’Euler
        S = S * (1 + r*dt + sigma*dW)

    # Payoff du call
    payoff[i] = max(S - K, 0)

####Prix Monte Carlo

# Actualisation
prix_MC = np.exp(-r*T) * np.mean(payoff)

print("Prix Monte Carlo :", prix_MC)

####Prix exact Black-Scholes

# Formule Black-Scholes
d1 = (np.log(S0/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
d2 = d1 - sigma*np.sqrt(T)

prix_BS = S0 * norm.cdf(d1) - K*np.exp(-r*T)*norm.cdf(d2)

print("Prix Black-Scholes :", prix_BS)

####Convergence Monte Carlo
# Moyennes cumulées
prix_cumule = np.exp(-r*T) * np.cumsum(payoff) / np.arange(1, M+1)

# Graphique
plt.plot(prix_cumule, label="Monte Carlo")
plt.axhline(prix_BS, color='red', label="Black-Scholes")

plt.title("Convergence Monte Carlo")
plt.xlabel("Nombre de simulations")
plt.ylabel("Prix du call")

plt.legend()
plt.grid()
plt.show()