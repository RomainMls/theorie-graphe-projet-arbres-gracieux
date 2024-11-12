# Trouve une solution gracieuse pour tous les arbres a x sommets
import networkx as nx

import modules.algorithmes as algo
import modules.dessiner_graphes as dg
import modules.statitstiques as stats

graphes = nx.read_graph6("data/trees14.g6")
nombreGraphes = len(graphes)
data = []
i = 0
for G in graphes:
   observation = algo.algorithme_hybride(G)
   data.append(observation)
   i+=1
   if not (i)%100:
      print(i)

stats.ecrire_data(data, "output/arbre14")