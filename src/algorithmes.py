# algorithmes.py
# contient les 3 algorithmes pour trouver une solution

import networkx as nx
import random
import time
from collections import deque

#Max d'itération que l'algo 2 peut faire.
#5000 par défault : bon compromis entre temps et nombre d'arbres gracieux trouvé
#Si on veut chercher jusqu'à trouver un arbre gracieux, mettre un plus grand nombre
MAX_ITERATIONS_PROBA = 5000

# G graphe et permutation f
def verifier_permutation(G, f):
   # verifier que f est une proposition valide
   n = len(f)
   if n != nx.number_of_nodes(G):
      return False

   # pour chaque element de f
   for i in range(n):

      # verifier que f[i] est dans les bornes
      if f[i] > n or f[i] < 0:
         return False
      
      # verifier que f[i] est unique
      for j in range(n):
         if f[i] == f[j] and i != j:
            return False

   # verifier que pour toute arete delta est unique
   k = nx.number_of_edges(G)
   liste = [None] * k
   i = 0

   for arete in G.edges():

      delta = abs(f[arete[0]] - f[arete[1]])
      liste[i] = delta 

      # verifier que delta est unique
      for j in range(k):
         if liste[i] == liste[j] and i != j:
            return False
         
      i += 1
         
   return True 

# G : graphe a analyser
def algorithme_backtrack(G):
   n = nx.number_of_nodes(G)
   f = [None] * n
   f[nx.center(G)[0]] = 0 

   return algorithme_backtrack_recursif(G, f, n, n - 1, 0)

# G : graphe a analyser
# f : permutation partielle a analyser
# n : nombre de sommets et longeur de la permutation
# m : permutation a attribuer a un sommet 
# k : nombre d'appels recursifs

# retour : 0 : bool solution trouvee. 1 : solution trouvee. 2 : bool seuil atteint 
def algorithme_backtrack_recursif(G, f, n, m , k):
   if m == 0:
      return True, f, False
   
   seuil = max(400 * (n ** 2) + 1000 * n + 5000, (n - 19) * 11000 - 1000)
   if k > seuil and seuil != 0: #Seuil definit seulement pour les arbres a plus de 19 sommets
      return False, [], True 
   
   # pour chaque sommet permute vp
   for vp in range(n):
      if f[vp] != None:
         
         iterateur = nx.neighbors(G, vp)
         # iterer pour chaque voisins de np non permute
         while True:
            try:
               v = next(iterateur)
               if f[v] != None: # sommet deja permute 
                  continue

               # vp et v voisins avec vp attribue mais pas v

               check = True

               if f[vp] + m > n:
                  check = False

               for i in range(n):
                  if f[i] == f[vp] + m and i != vp:
                     check = False 

               if check: #Cas ou le label f(vp) + m est valide et pas encore utilise
                  f[v] = f[vp] + m
                  return_recursif = algorithme_backtrack_recursif(G, f, n, m - 1, k + 1)
                  k = return_recursif[2]
                  if not return_recursif[0]:
                     f[v] = None
                     continue
                  else:
                     return return_recursif

               check = True

               if f[vp] - m <= 0:
                  check = False

               for i in range(n):
                  if f[i] == f[vp] - m and i != vp:
                     check = False

               if check: #Cas ou le label f(vp) - m est valide et pas encore utilise
                  f[v] = f[vp] - m
                  return_recursif = algorithme_backtrack_recursif(G, f, n, m - 1, k + 1)
                  k = return_recursif[2]
                  if not return_recursif[0]:
                     f[v] = None
                     continue
                  else:
                     return return_recursif
            
            except StopIteration:
               break
         
   return False, [], False

def eval(G, f):
   n = nx.number_of_nodes(G)
   if n != len(f):
      return False

   # Faire le set Im(g), qui comporte toutes les différences entre les sommets voisins
   Im_g = set()
   for arete in nx.edges(G):
      delta = abs(f[arete[0]] - f[arete[1]])
      Im_g.add(delta)
   
   somme = 0
   for i in range(1, n):
      if i not in Im_g:
         somme += i
   return somme

# retour : 0 : bool permutation trouvee. 1 : permutation trouvee
def algorithme_probabilise(G):   
   t = 100.0 # Temperature
   a = 0.999 # Facteur de refroidissement pour la temperature
   nb_iterations = 0
   n = nx.number_of_nodes(G)

   f = [None] * n
   for i in range(n): #Permutation identite : le sommet 0 a le label 0, le sommet 1 a le label 1, ...
      f[i] = i
   
   f_copie = f.copy() #Copie pour effectuer les permutations temporaires

   v = eval(G, f)

   memoireSwaps = deque(maxlen=(n//3) + 1) # file FIFO de n//3 elements + celui en cours

   while v != 0 and nb_iterations <= MAX_ITERATIONS_PROBA:

      # x,y sont des sommets
      # dans f se trouvent leur label
      liste_paires_sommets = []
      for i in range(0, 2 * n): #Choisir aleatoirement 2n paires de sommets
         x, y = random.randint(0, n - 1),random.randint(0, n - 1)
         liste_paires_sommets.append((x,y))

      #Pour toutes les paires de sommets x,y on permute, on évalue, on sauvegarde la permutation et son évaluation
      vp_liste = []
      for (x,y) in liste_paires_sommets:
         #Swap f(x) et f(y)
         f_copie[x] = f[y]
         f_copie[y] = f[x]

         vp = eval(G, f_copie)
         vp_liste.append([vp, (x,y)])

         #Remettre la copie à son état d'origine
         f_copie[x] = f[x]
         f_copie[y] = f[y]

      #Prendre la paire qui minimise Eval
      pire_somme = 0
      for i in range(n):
         pire_somme += i

      vpMin = [pire_somme, (0, 0)]
      for element in vp_liste:
         if element[0] <= vpMin[0]:
            vpMin = [element[0], element[1]]
      #On a la paire de sommets qui minimise eval dans vpMin sous la forme [Eval, (x,y)]

      swapAvant = False
      if (f[vpMin[1][0]], f[vpMin[1][1]]) in memoireSwaps or (f[vpMin[1][1]], f[vpMin[1][0]]) in memoireSwaps:
         swapAvant = True

      if not swapAvant:
         if v > vpMin[0] or random.random() < t/150.0:
            f[vpMin[1][0]] = f_copie[vpMin[1][1]] #Swap f(x) et f(y)
            f[vpMin[1][1]] = f_copie[vpMin[1][0]]
            memoireSwaps.append((f[vpMin[1][0]], f[vpMin[1][1]]))
            v = vpMin[0] #Update v par le minimum
            
      elif vpMin[0] == 0:
            f[vpMin[1][0]] = f_copie[vpMin[1][1]] #Swap f(x) et f(y)
            f[vpMin[1][1]] = f_copie[vpMin[1][0]]
            memoireSwaps.append((f[vpMin[1][0]], f[vpMin[1][1]]))
            v = vpMin[0]
      t *= a
      f_copie = f.copy()
      nb_iterations += 1

      if nb_iterations % 250 == 0:
         t = 100.0

   if nb_iterations > MAX_ITERATIONS_PROBA:
      return True, f
   return False, f
   
# retour : 0 : bool permutation trouvee. 1 : permutation trouvee. 2 : bool utilisation algo2. 3 : bool seuil atteint algo1. 4 : temps algo1. 5 : temps algo2. 
def algorithme_hybride(G):
   debut = time.time()
   retour1 = algorithme_backtrack(G)
   delta1 = time.time() - debut
   if retour1[0]:
      return True, retour1[1], False, False, delta1, 0
   debut = time.time()
   retour2 = algorithme_probabilise(G)
   delta2 = time.time() - debut
   if retour2[0]:
      return True, retour2[1], True, retour1[2], delta1, delta2
   return False, [], True, retour1[2], delta1, delta2 