import csv
import time

import networkx as nx

import algorithmes as algo
import dessiner_graphes as dg
import stats

nombreSommets = 10
nombreGraphes = 10
data = []
tempsTotal = 0
grapheAffiche = False
for i in range(nombreGraphes):
   graphe = nx.random_tree(nombreSommets)
   retour = algo.algorithme_hybride(graphe)
   if retour[0] and not grapheAffiche:
      #dg.dessiner_graphe(graphe)
      dg.dessiner_graphe_solution(graphe, retour[1])
      #grapheAffiche = True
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





