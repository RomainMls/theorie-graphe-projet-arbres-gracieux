# Trouve une solution gracieuse pour tous les arbres a x sommets
import networkx as nx

import modules.algorithmes as algo
import modules.dessiner_graphes as dg
import modules.statitstiques as stats

graphes = nx.read_graph6("data/trees14.g6")
nombreGraphes = len(graphes)
data = []
tempsTotal = 0
i = 0
for G in graphes:
   observation = algo.algorithme_hybride(G)
   data.append(observation)
   tempsTotal += observation['TempsTotal']
   i+=1
   if not (i)%100:
      print(i)

print("Temps total d'excecution en secondes : ", tempsTotal)

stats.print_statistiques_data(data)