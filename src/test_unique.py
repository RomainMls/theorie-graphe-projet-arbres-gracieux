# Test l'algorithme pour un graphe donnes
import networkx as nx

import modules.algorithmes as algo
import modules.dessiner_graphes as dg
import modules.statitstiques as stat

graphe = nx.read_graph6("src/data/graphe.g6")
#graphe = nx.random_tree(25)
dg.dessiner_graphe(graphe)
observation = algo.algorithme_hybride(graphe)
if observation['Reussi']:
   dg.dessiner_graphe_evaluation(graphe, observation['Evaluation'])

stat.print_observation(observation)