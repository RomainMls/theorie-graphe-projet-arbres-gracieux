# Trouve une solution gracieuse pour tous les arbres a x sommets
import networkx as nx
from os import path
import os

import modules.algorithmes as algo
import modules.dessiner_graphes as dg
import modules.statitstiques as stats

'''
Trouve tous les graphes a n sommets (4 <= n <= 20).
Enregistre les statistiques dans un fichier dans /output
'''
def excecuter_graphes(n):
   graphes = nx.read_graph6(path.join("source", "data", f"trees{n}.g6"))
   data = []
   for G in graphes:
      observation = algo.algorithme_hybride(G)
      data.append(observation)

   os.makedirs("output", exist_ok=True)
   stats.ecrire_data(data, path.join("output", f"arbre{n}"))

excecuter_graphes(12)