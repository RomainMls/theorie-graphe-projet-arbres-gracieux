import networkx as nx
import matplotlib.pyplot as plt

import dessiner_graphes as dg
import algorithmes as algo

graphes = nx.read_graph6("data/trees15.g6")
G = graphes[len(graphes)//3]
longueur = nx.number_of_nodes(G)

print(nx.center(G))

retourAlgo = algo.algorithme_backtrack(G)

print("Booleen retourne", retourAlgo[0]) 

if retourAlgo[0] == True:
   f = retourAlgo[1]
   print(f)
   algo.verifier_permutation(G, f)
   dg.dessiner_graphe_permutation(G, f)

else:
   dg.dessiner_graphe(G)





G = graphes[2 * len(graphes)//3]
longueur = nx.number_of_nodes(G)

print(nx.center(G))

retourAlgo = algo.algorithme_backtrack(G)

print("Booleen retourne", retourAlgo[0]) 

if retourAlgo[0] == True:
   f = retourAlgo[1]
   print(f)
   algo.verifier_permutation(G, f)
   dg.dessiner_graphe_permutation(G, f)

else:
   dg.dessiner_graphe(G)