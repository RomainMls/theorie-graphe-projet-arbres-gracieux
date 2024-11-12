# Evalue la performance de l'algorithme 3 sur x arbres n sommets
import networkx as nx

import modules.algorithmes as algo
import modules.dessiner_graphes as dg
import modules.statitstiques as stats

nombreSommets = 25
nombreGraphes = 1000
data = []
tempsTotal = 0
for i in range(nombreGraphes):
   observation = algo.algorithme_hybride(nx.random_tree(nombreSommets))
   tempsTotal += observation['TempsTotal']
   data.append(observation) 
   if not i%100:
      print(i)

print("Temps total d'excecution en secondes : ", tempsTotal)

stats.print_statistiques_data(data)
