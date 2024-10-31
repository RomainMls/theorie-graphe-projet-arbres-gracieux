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
def algorithme_backtrack_recursif(G, f, n, m , k):
   print(f)
   if m == 0:
      return True, f, k
   
   seuil = max(0, (n-19)*11000 - 1000)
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

   somme = 0
   for i in range(1, n):
      for arete in G.edges():
         present = False # booleen indiquant si i est dans Im(g)
         delta = abs(f[arete[0]] - f[arete[1]]) 
         if i == delta: 
            present = True 
         
      if not present: # i appartient a {1, .. , n-1} \ Im(g)
         somme += i
   
   return somme

def algorithme_probabilise(G):
   a = 0.99
   t = 100.0
   n = nx.number_of_nodes(G)
   f = [] * n
   for i in range(n):
      f[n] = n


   v = eval(G, f)
   while v != 0:
      
      memoireSwaps = deque(maxlen=n//3)
      fp1 = [] * n
      fp2 = [] * n

      fp1 = [] = f
      x1 = random.choice(f)
      y1 = random.choice(f)
      fp1[x1] = f[y1]
      fp1[y1] = f[x1]
      eval1 = eval(G, fp1)

      for i in range(2 * n):
         fp2 = [] = f
         x2 = random.choice(f)
         y2 = random.choice(f)
         fp2[x2] = f[y2]
         fp2[y2] = f[x2]
         eval2 = eval(G, fp1)
         if eval2 < eval1:
            fp1 = fp2
            x1 = x2
            y1 = y2
   
      # fp1, x1, y1 and eval1 are the minimum 
      if (x1, y1) in memoireSwaps and (y1, x1) in memoireSwaps:
         if eval1 == 0:
            f = fp1
            v = eval1
         else:
            if v > eval1:
               v = eval1
               f = fp1
            else:
               if random.random() < t/200.0:
                  v = eval1
                  f = fp1
      t *= a
   return f