# Evalue la performance de l'algorithme 3 sur x arbres n sommets
import networkx as nx
from os import path

import modules.algorithmes as algo
import modules.dessiner_graphes as dg
import modules.statitstiques as stats

nombreSommets = 20
nombreGraphes = 10000
data = []
for i in range(nombreGraphes):
   observation = algo.algorithme_hybride(nx.random_tree(nombreSommets, seed=i))
   data.append(observation) 
   if not (i+1) % 100:
      print(i+1)

stats.ecrire_data(data, path.join("output", "test_performance"))
