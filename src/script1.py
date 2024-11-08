import csv
import time

import networkx as nx
from matplotlib import pyplot as plt

import algorithmes as algo
import dessiner_graphes as dg
import stats

graphes = nx.read_graph6("data/trees13.g6")
nombreGraphes = len(graphes)
data = []
tempsTotal = 0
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

print("Temps total d'excecution en secondes : ", tempsTotal)

stats.print_statistiques_data(data)