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

# observations a etudioer
# temps de l'algo1 si il reussi vs si il rate a cause du seuil vs si il rate a cause de ses limitations
# temps de l'algo2 quand il reussi vs quand il rate
# summary du temps pour les 3 algos quand ils reussissent

cond1 = [obs['temps1'] for obs in data if obs['succes'] and not obs['algo2']]
cond2 = [obs['temps1'] for obs in data if obs['succes'] and obs['algo2'] and not obs['seuil']]
cond3 = [obs['temps1'] for obs in data if obs['succes'] and obs['algo2'] and obs['seuil']]
plt.figure(figsize=(10, 6))
plt.boxplot([cond1, cond2, cond3], labels=['algo1 reussi', 'algo1 rate et non seuil', 'algo1 rate et seuil'])
plt.title('Boxplot of num_value for Different Boolean Conditions')
plt.ylabel('num_value')
plt.show()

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


