import networkx as nx

import dessiner_graphes as dg
import algorithmes as algo
import time

graphes = nx.read_graph6("data/trees15.g6")
G = graphes[5 * len(graphes)//6]
f = algo.algorithme_hybride(G)
print(f"Statut : {algo.verifier_permutation(G, f)}")
dg.dessiner_graphe_permutation(G, f)