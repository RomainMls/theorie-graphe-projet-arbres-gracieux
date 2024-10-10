# algorithmes.py
# contient les 3 algorithmes pour trouver une solution

import networkx as nx
import matplotlib.pyplot as plt

# G graphe et permutation f
def verifier_permutation(G, f):

   # verifier que f est une proposition valide
   n = len(f)
   if n != nx.number_of_nodes(G):
      print("Erreur dans verifier_permutation() : la longeur de la permutation est differente du nombre de sommet de G")
      return False

   # pour chaque element de f
   for i in range(n):

      # verifier que f[i] est dans les bornes
      if f[i] > n or f[i] < 0:
         print("Erreur dans verifier_permutation() : un element de f n'est pas dans les bornes")
         return False
      
      # verifier que f[i] est unique
      for j in range(n):
         if f[i] == f[j] and i != j:
            print("Erreur dans verifier_permutation() : tous les elements de f ne sont pas uniques")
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
            print("Erreur dans verifier_permutation() : un delta n'est pas unique")
            print(delta)
            return False
         
      i+=1
         
   return True 
