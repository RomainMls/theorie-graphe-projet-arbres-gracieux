# dessiner_graphes.py

import networkx as nx
import matplotlib.pyplot as plt

# G : graphe a dessiner
# f : liste representant la permutation
def dessiner_graphes(G, f):
    # dessiner le graphe
   nx.draw(G)
   plt.show()

# G : graphe a dessiner
# f : liste representant la permutation 
def dessiner_graphes_permutation(G, f):
   
   # attribuer pour chaque sommet sa permutation
   for sommet in G.nodes():
      nx.set_node_attributes(G, {sommet: {'f': f[sommet]}})

   # calculer delta pour chaque arrete et l'attribuer
   for arrete in G.edges:
      delta = abs(f[arrete[0]] - f[arrete[1]])
      nx.set_edge_attributes(G, {arrete: {'g': delta}})

   pos = nx.spring_layout(G, seed=0)

   permutation = nx.get_node_attributes(G, 'f')
   g = nx.get_edge_attributes(G, 'g')
   

   # definir la position des indices de chaque sommets
   pos_indices = {sommet: (x+0.1, y+0.1) for sommet, (x,y) in pos.items()}

   # dessiner le graphe
   nx.draw_networkx(G, pos, node_size=600)
   # dessiner les indices de chaque sommet 
   nx.draw_networkx_labels(G, pos_indices, labels=permutation, font_color='red')
   # draw edge attributes
   nx.draw_networkx_edge_labels(G, pos, edge_labels=g)

   plt.show()