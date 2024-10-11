# algorithmes.py
# contient les 3 algorithmes pour trouver une solution

import networkx as nx
import matplotlib.pyplot as plt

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

   # verifier que pour toute arrete delta est unique
   k = nx.number_of_edges(G)
   liste = [None] * k
   i = 0

   for arrete in G.edges():

      delta = abs(f[arrete[0]] - f[arrete[1]])
      liste[i] = delta 

      # verifier que delta est unique
      for j in range(k):
         if liste[i] == liste[j] and i != j:
            return False
         
      i+=1
         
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
def algorithme_backtrack_recursif(G, f, n, m ,k):

   if m == 0:
      return True, f, k
   
   #if k > n * 1000:
   #   return False,  [], k
   
   # pour chaque sommet permute vp
   for vp in range(n):
      if f[vp] != None:
         
         iterateur = G.neighbors(vp)
         # iterer pour chaque voisins de np non permute
         while True:
            try:
               v = next(iterateur)
               if f[v] != None: # sommet deja permute 
                  continue

               # vp et v voisins avec vp attribuer mais pas v

               check = True

               if f[vp] + m >= n:
                  check = False

               for i in range(n):
                  if f[i] == f[vp] + m and i != vp:
                     check = False 

               if check:
                  f[v] = f[vp] + m
                  return_recursif = algorithme_backtrack_recursif(G, f, n, m - 1, k + 1)
                  k = return_recursif[2]
                  if return_recursif[0] == False:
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

               if check:
                  f[v] = f[vp] - m
                  return_recursif = algorithme_backtrack_recursif(G, f, n, m - 1, k + 1)
                  k = return_recursif[2]
                  if return_recursif[0] == False:
                     f[v] = None
                     continue
                  else:
                     return return_recursif
            
            except StopIteration:
               break  # Exit the loop when there are no more elements
         
   return False, [], k