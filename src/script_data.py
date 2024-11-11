# Trouve une solution gracieuse pour tous les arbres a x sommets
import networkx as nx

import modules.algorithmes as algo
import modules.dessiner_graphes as dg
import modules.statitstiques as stats

graphes = nx.read_graph6("data/trees18.g6")
nombreGraphes = len(graphes)
data = []
tempsTotal = 0
i = 0
for G in graphes:
   retour = algo.algorithme_hybride(G)
   observation = {
      'Reussi': retour[0],
      'Algorithme 2': retour[2],
      'Seuil': retour[3],
      'Temps1': retour[4],
      'Temps2': retour[5],
      'Temps3': retour[4] + retour[5]
   }
   data.append(observation)  
   tempsTotal += retour[4] + retour[5]
   i+=1
   if not (i)%100:
      print(i)

print("Temps total d'excecution en secondes : ", tempsTotal)

stats.print_statistiques_data(data)