import networkx as nx

import algorithmes as algo
import dessiner_graphes as dg
import stats

nombreSommets = 25
nombreGraphes = 1000
data = []
tempsTotal = 0
for i in range(nombreGraphes):
   retour = algo.algorithme_hybride(nx.random_tree(nombreSommets))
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

print("Temps total d'excecution en secondes : ", tempsTotal)

stats.print_statistiques_data(data)
