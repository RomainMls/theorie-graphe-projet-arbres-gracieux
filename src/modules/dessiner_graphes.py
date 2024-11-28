# dessiner_graphes.py

import networkx as nx
from matplotlib import pyplot as plt

# G : graphe a dessiner
def dessiner_graphe(G):
    # dessiner le graphe
   nx.draw(G, with_labels=True, node_color='lightblue')
   plt.show()

# G : graphe a dessiner
# f : liste representant la permutation 
def dessiner_graphe_evaluation(G, f):
   
   # attribuer pour chaque sommet sa permutation
   for sommet in G.nodes():
      nx.set_node_attributes(G, {sommet: {'f': f[sommet]}})

   # calculer delta pour chaque arete et l'attribuer
   for arete in G.edges:
      delta = abs(f[arete[0]] - f[arete[1]])
      nx.set_edge_attributes(G, {arete: {'g': delta}})

   pos = nx.spring_layout(G, seed=0)

   permutation = nx.get_node_attributes(G, 'f')
   g = nx.get_edge_attributes(G, 'g')
   

   # definir la position des indices de chaque sommets
   pos_indices = {sommet: (x, y+0.1) for sommet, (x,y) in pos.items()}

   # dessiner le graphe
   nx.draw(G, pos, node_size=300, node_color='lightblue', with_labels=True)
   # dessiner les indices de chaque sommet 
   nx.draw_networkx_labels(G, pos_indices, labels=permutation, font_color='red')
   # draw edge attributes
   nx.draw_networkx_edge_labels(G, pos, edge_labels=g)

   plt.show()