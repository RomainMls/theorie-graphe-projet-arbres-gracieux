import networkx as nx
import time

import algorithmes as algo
import dessiner_graphes as dg
import stats

nombreSommets = 25
nombreGraphes = 100
data = []
for i in range(nombreGraphes):
   tempsInitial = time.time()
   retour = algo.algorithme_probabilise(nx.random_tree(nombreSommets))
   delta = time.time() - tempsInitial
   observation = {
      'Reussi': retour[0],
      'Temps': delta
   }
   data.append(observation)  
   print(i)

stats.print_statistiques_data_algorithme2(data)