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

   done = False
   '''
   Il faut s'assurer que chaque arete possede un delta unique
   considerons tous les couples d'arretes,
   il faut interdire qu'elles possedes un delta unique
   '''
   for coupleArretes in itertools.combinations(G.edges(), 2):
      if not done:
         print(coupleArretes)
      '''
      coupleArretes est notre couple d'arretes.
      Iterons pour chaque delta possible.
      '''
      for k in range(1, n):
         if not done:
            print(k)
         '''
         Nous devons interdire que les arretes prennent
         k comme delta simultanemant.
         '''
         for numerotations in itertools.permutations([(a, a + k) for a in range(n - k)], 2):
            if not done:
               print(numerotations)
               done = True
            '''
            numerotations retient la numerotations des 4 sommets a interdire.
            clause est la clause indiquant qu'au moins 1 des 4 sommets
            n'est pas numerote comme dans numerotations.
            '''
            clause: list[int] = []
            clause.append(-f(coupleArretes[0][0], numerotations[0][0], n))
            clause.append(-f(coupleArretes[0][1], numerotations[0][1], n))
            clause.append(-f(coupleArretes[1][0], numerotations[1][0], n))
            clause.append(-f(coupleArretes[1][1], numerotations[1][1], n))
            fnc.append(clause)

   return fnc

def decoder_solution(G, solution):
   n = nx.number_of_nodes(G)
   f = [None] * n
   for proposition in solution:
      if proposition > 0:
         v, k = decode(proposition, n)
         f[v] = k
   
   return f


def algo_sat(G):
   fnc_list = encoder_fnc(G)
   fnc = CNF(from_clauses=fnc_list)
   solver = Solver(bootstrap_with=fnc)
   if not solver.solve():
      print("Aucune solution trouvee")
   else : 
      solution = solver.get_model()
      print("Solution trouvee")
      f = decoder_solution(G, solution)
      return True, f
   return False
