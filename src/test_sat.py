# Test l'algorithme pour un graphe donnes
import networkx as nx
from os import path

import modules.algorithmeFNC as fnc
import modules.algorithmes as algo
import modules.dessiner_graphes as dg
import modules.statitstiques as stat

#graphe = nx.read_graph6(path.join("src", "data", "graphe.g6"))
graphe = nx.random_tree(10)
dg.dessiner_graphe(graphe)
observation = fnc.algo_sat(graphe)
if observation[0]:
   print("Solution trouvee")
   print(observation[1])
   dg.dessiner_graphe_evaluation(graphe, observation[1])
   if algo.verifier_evaluation(graphe, observation[1]):
      print("Solution correcte")
   else :
      print("Solution non correcte")