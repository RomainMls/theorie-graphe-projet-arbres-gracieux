# Test l'algorithme pour un graphe donne
import networkx as nx

import modules.algorithmes as algo
import modules.dessiner_graphes as dg
import modules.statitstiques as stat

graphe = nx.read_graph6("graphe.g6")
dg.dessiner_graphe(graphe)
retour = algo.algorithme_hybride(graphe)
if retour[0]:
   dg.dessiner_graphe_evaluation(graphe, retour[1])

# print les donnees de retour