import networkx as nx
from pysat.formula import CNF
from pysat.solvers import Solver 
import itertools

def f(v, k, n):
   f = n * v + k + 1
   return f

def decode(f, n):
   v = (f-1)//n
   k = f - (n * v) - 1
   return v, k

def encoder_fnc(G: nx.Graph):
   fnc: list[list[int]] = []
   n = nx.number_of_nodes(G)
   for v in range(n):
      clause: list[int] = []
      for k in range(n):
         clause.append(f(v, k, n))
      fnc.append(clause)
      # sommet v n'est pas attibue a deux nombres
      for paire in itertools.combinations(range(n), 2):
         fnc.append([-f(v, paire[0], n), -f(v, paire[1], n)])
      
   
   for k in range(n):
      clause: list[int] = []
      for v in range(n):
         clause.append(f(v, k, n))
      fnc.append(clause)
      # un numero n'est pas attribue a deux sommets
      for paire in itertools.combinations(range(n), 2): # paires de sommets
         fnc.append([-f(paire[0], k, n), -f(paire[1], k, n)])

   '''
   Il faut s'assurer que chaque arete possede un delta unique
   considerons tous les couples d'arretes,
   il faut interdire qu'elles possedes un delta unique
   '''
   for coupleArretes in itertools.combinations(G.edges(), 2):
      '''
      coupleArretes est notre couple d'arretes.
      Iterons pour chaque delta possible.
      '''
      for k in range(1, n):
         '''
         Nous devons interdire que les arretes prennent
         k comme delta simultanemant.
         '''
         for numerotations in itertools.permutations([(a, a + k) for a in range(n - k)], 2):
            if coupleArretes == ((0,1), (2, 3)) or coupleArretes == ((2, 3), (0,1)):
               print(k)
               print(coupleArretes)
               print(numerotations)
 
            '''
            numerotations retient la numerotations des 4 sommets a interdire.
            clause est la clause indiquant qu'au moins 1 des 4 sommets
            n'est pas numerote comme dans numerotations.
            '''

            '''
            Je dois avouer que ce n'est pas le code le plus beau mais
            il est rempli d'amour. Vous devez l'accepter comme il est.
            '''
            clause: list[int] = []
            clause.append(-f(coupleArretes[0][0], numerotations[0][0], n))
            clause.append(-f(coupleArretes[0][1], numerotations[0][1], n))
            clause.append(-f(coupleArretes[1][0], numerotations[1][0], n))
            clause.append(-f(coupleArretes[1][1], numerotations[1][1], n))
            fnc.append(clause)
            clause2: list[int] = []
            clause2.append(-f(coupleArretes[0][0], numerotations[0][1], n))
            clause2.append(-f(coupleArretes[0][1], numerotations[0][0], n))
            clause2.append(-f(coupleArretes[1][0], numerotations[1][0], n))
            clause2.append(-f(coupleArretes[1][1], numerotations[1][1], n))
            fnc.append(clause2)
            clause3: list[int] = []
            clause3.append(-f(coupleArretes[0][0], numerotations[0][0], n))
            clause3.append(-f(coupleArretes[0][1], numerotations[0][1], n))
            clause3.append(-f(coupleArretes[1][0], numerotations[1][1], n))
            clause3.append(-f(coupleArretes[1][1], numerotations[1][0], n))
            fnc.append(clause3)
            clause4: list[int] = []
            clause4.append(-f(coupleArretes[0][0], numerotations[0][1], n))
            clause4.append(-f(coupleArretes[0][1], numerotations[0][0], n))
            clause4.append(-f(coupleArretes[1][0], numerotations[1][1], n))
            clause4.append(-f(coupleArretes[1][1], numerotations[1][0], n))
            fnc.append(clause4)

   return fnc

def decoder_solution(G, solution):
   n = nx.number_of_nodes(G)
   f = [None] * n
   for proposition in solution:
      if proposition > 0:
         v, k = decode(proposition, n)
         f[v] = k
   
   return f

import time
def algo_sat(G):
   debut = time.time()
   fnc_list = encoder_fnc(G)
   print(time.time() - debut)

   fnc = CNF(from_clauses=fnc_list)
   solver = Solver(bootstrap_with=fnc)
   
   debut = time.time()
   if not solver.solve():
      print("Aucune solution trouvee")
   else : 
      solution = solver.get_model()
      print("Solution trouvee")
      f = decoder_solution(G, solution)
      print(time.time() - debut)
      return True, f
   print(time.time() - debut)
   return False
