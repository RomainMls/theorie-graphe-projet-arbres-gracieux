# algorithmes.py
# contient les 3 algorithmes pour trouver une solution

import networkx as nx
import random
from collections import deque

# G graphe et permutation f
def verifier_permutation(G, f):
   # verifier que f est une proposition valide
   n = len(f)
   if n != nx.number_of_nodes(G):
      return False

   # pour chaque element de f
   for i in range(n):

      # verifier que f[i] est dans les bornes
      if f[i] >= n or f[i] < 0:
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
def algorithme_backtrack_recursif(G, f, n, m , k):
   if m == 0:
      return True, f, k
   
   seuil = max(0, (n - 19) * 11000 - 1000)
   if k > seuil and seuil != 0: #Seuil definit seulement pour les arbres a plus de 19 sommets
      return False, [], k
   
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

               if f[vp] + m >= n:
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
         
   return False, [], k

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

def algorithme_probabilise(G):
   t = 100.0 # Temperature
   a = 0.99 # Facteur de refroidissement pour la temperature

   n = nx.number_of_nodes(G)
   nb_min_local_stagn = 0 #Ajout d'un compteur de stagnation pour ne pas stagner à un minimuum local
   NB_MAX_STAGN = n//2

   f = [None] * n
   for i in range(n): #Permutation identite : le sommet 0 a le label 0, le sommet 1 a le label 1, ...
      f[i] = i

   f_copie = f.copy()

   v = eval(G, f)
   v_avant = v

   while v != 0:
      
      if nb_min_local_stagn > NB_MAX_STAGN:
         return algorithme_probabilise(G)
         
      memoireSwaps = deque(maxlen=(n//3) + 1) # file FIFO de n//3 elements + celui en cours

      # x,y sont des sommets
      # dans f se trouvent leur label
      liste_paires_sommets = []
      for i in range(0, 2 * n): #Choisir aleatoirement 2n paires de sommets
         x = random.randint(0, n - 1)
         y = random.randint(0, n - 1)
         liste_paires_sommets.append((x,y))

      #Retenir les f(x) et f(y) swap dans les n/3 itérations d avant
      val_swap = []
      for paires in liste_paires_sommets:
         val_swap.append((f[paires[0]], f[paires[1]]))
      memoireSwaps.append(val_swap)

      #Pour toutes les paires de sommets x,y
      vp_liste = []
      for paires in liste_paires_sommets:
         #Swap f(x) et f(y)
         f_copie[paires[0]] = f[paires[1]]
         f_copie[paires[1]] = f[paires[0]]

         #Calculate Eval for the modified labeling
         vp = eval(G, f_copie)
         vp_liste.append([vp, paires])

         #Restore status
         f_copie[paires[0]] = f[paires[0]]
         f_copie[paires[1]] = f[paires[1]]

      #Prendre la paire qui minimise Eval
      pire_somme = 0
      for i in range(n):
         pire_somme += i

      vpMin = [pire_somme, (0, 0)]
      for element in vp_liste:
         if element[0] <= vpMin[0]:
            vpMin = [element[0], element[1]]
      
      swapAvant = False
      for iterations in list(memoireSwaps)[:-1]: #On enlève les éléments de l'itérations en cours
         if (f[vpMin[1][0]], f[vpMin[1][1]]) or (f[vpMin[1][1]], f[vpMin[1][0]]) in iterations:
            swapAvant = True

      if not swapAvant:
         if v > vpMin[0]:
            f[vpMin[1][0]] = f_copie[vpMin[1][1]] #Swap f(x) et f(y)
            f[vpMin[1][1]] = f_copie[vpMin[1][0]]
            v = vpMin[0] #Update v par le minimum
         else:
            if random.random() < t/200.0:
               f[vpMin[1][0]] = f_copie[vpMin[1][1]] #Swap f(x) et f(y)
               f[vpMin[1][1]] = f_copie[vpMin[1][0]]
               v = vpMin[0]
      else:
         if vpMin[0] == 0:
            f[vpMin[1][0]] = f_copie[vpMin[1][1]] #Swap f(x) et f(y)
            f[vpMin[1][1]] = f_copie[vpMin[1][0]]
            v = vpMin[0]

      if v_avant == v:
         nb_min_local_stagn += 1
      else:
         nb_min_local_stagn = 0

      v_avant = v
      t *= a

   return f

def algorithme_hybride(G):
   retour = algorithme_backtrack(G)
   if retour[0]:
      return retour[1]
   else:
      return algorithme_probabilise(G)