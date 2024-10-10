import networkx as nx
import matplotlib.pyplot as plt

import dessiner_graphes as dg
import algorithmes as algo

graphes = nx.read_graph6("data/trees05.g6")
G = graphes[len(graphes)//2]
longueur = nx.number_of_nodes(G)

#f = [None] * longueur
#for i in range(longueur):
#   f[i] = longueur -1 - i

f = [2, 4, 3, 1, 0]

print(algo.verifier_permutation(G, f))

dg.dessiner_graphes_permutation(G, f)

