import networkx as nx

import dessiner_graphes as dg
import algorithmes as algo
import time

graphes = nx.read_graph6("data/trees15.g6")

counter_T = 0
counter_F = 0
for G in graphes:
   debut = time.time()
   f = algo.algorithme_hybride(G)
   delta = time.time() - debut
   print(f"Statut : {algo.verifier_permutation(G, f)}. Trouvé en {delta} secondes")
   if algo.verifier_permutation(G, f):
      counter_T += 1
   else:
      counter_F += 1

print({counter_F/(counter_F + counter_T)})
