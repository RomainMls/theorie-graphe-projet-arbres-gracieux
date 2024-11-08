import networkx as nx
from matplotlib import pyplot as plt
import csv
import numpy as np
import time

import dessiner_graphes as dg
import algorithmes as algo

graphes = nx.read_graph6("data/trees14.g6")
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
cond2 = [obs['temps1'] for obs in data if obs['algo2'] and not obs['seuil']]
cond3 = [obs['temps1'] for obs in data if obs['algo2'] and obs['seuil']]

cond4 = [obs['temps2'] for obs in data if obs['algo2'] and obs['succes']]
cond5 = [obs['temps2'] for obs in data if obs['algo2'] and not obs['succes']]

def print_summary(observation):
    print("moyenne : ", 1000 * np.mean(observation))
    print("medianne : ", 1000 * np.median(observation))
    print("minimum", 1000 * np.min(observation))
    print("q1 : ", 1000 * np.percentile(observation, 25))
    print("q3 : ", 1000 * np.percentile(observation, 75))
    print("max : ", 1000 * np.max(observation))

print("algo2 reussi")
print_summary(cond4)
print("algo2 rate")
print_summary(cond5)
print(len(cond4)/len(cond4)+len(cond5))

plt.figure(figsize=(10, 6))
plt.boxplot([cond4, cond5], labels=['algo2 reussi', 'algo2 rate'])
plt.title('Boxplot of num_value for Different Boolean Conditions')
plt.ylabel('num_value')
plt.show()


