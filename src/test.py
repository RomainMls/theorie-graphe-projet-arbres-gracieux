import networkx as nx
from matplotlib import pyplot as plt
import csv
import numpy as np
import time

import dessiner_graphes as dg
import algorithmes as algo

graphes = nx.read_graph6("data/trees13.g6")
# nombres d'observations 
n = len(graphes)
data = []
debut = time.time()
for G in graphes:
   retour = algo.algorithme_hybride(G)
   observation = {
      'succes': retour[0],
      'algo2': retour[2],
      'seuil': retour[3],
      'temps1': retour[4],
      'temps2': retour[5],
      'temps3': retour[4] + retour[5]
   }
   data.append(observation)

delta = time.time() - debut

with open('output_data.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['succes', 'algo2', 'seuil', 'temps1', 'temps2', 'temps3'])
    for obs in data:
        writer.writerow([
            obs['succes'],
            obs['algo2'],
            obs['seuil'],
            obs['temps1'],
            obs['temps2'],
            obs['temps3']
        ])


