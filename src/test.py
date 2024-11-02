import networkx as nx

import dessiner_graphes as dg
import algorithmes as algo
import time

def test_tous_graphes():
   graphes = nx.read_graph6("data/trees13.g6")
   counter_T = 0
   counter_F = 0
   debutTotal = time.time()
   for G in graphes:
      debut = time.time()
      f = algo.algorithme_hybride(G)
      delta = time.time() - debut
      if algo.verifier_permutation(G, f):
         counter_T += 1
      else:
         counter_F += 1
         print(f"Indice d'un arbre non résolu : {counter_T + counter_F - 1}")
   deltaTotal = time.time() - debutTotal
   print(f"Temps total {deltaTotal} secondes")
   print({counter_F/(counter_F + counter_T)})


test_tous_graphes()