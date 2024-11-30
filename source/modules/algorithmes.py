import random
import time

from collections import deque
import networkx as nx

''''
Input :
G : Graphe a analyser
f : Evalutation a verifier
Output : 
Bool, vrai ssi f est une solution gracieuse de G
'''
def verifier_evaluation(G, f):
   n = len(f)
   if n != nx.number_of_nodes(G):
      return False

   if n != nx.number_of_edges(G) + 1:
      return False

   for i in range(n):
      if f[i] > n or f[i] < 0: # verifie que f(i) est dans les bornes {0,...,n - 1}
         return False
      
      for j in range(n):
         if f[i] == f[j] and i != j: # verifie que f(i) est unique et donc f est injective
            return False

   listeDelta = [None] * (n-1)
   i = 0

   for arete in G.edges():
      delta = abs(f[arete[0]] - f[arete[1]])
      listeDelta[i] = delta 

      # verifier que chaque delta est unique
      for j in range(n-1):
         if listeDelta[i] == listeDelta[j] and i != j:
            return False
         
      i += 1
         
   return True 

'''
Input :
G : Graphe a analyser
Output :
0 : Booleen, vrai ssi la fonction trouve une solution
1 : Une solution gracieuse si la fonction en trouve une
2 : Booleen, vrai si l'algorithme s'arrete car il depasse le seuil
'''
def algorithme_backtrack(G):
   n = nx.number_of_nodes(G)
   if n != nx.number_of_edges(G) + 1:
      return False
   f = [None] * n # Evalution vue comme permutation des sommets
   f[nx.center(G)[0]] = 0 # Numeroter le centre 0
   return algorithme_backtrack_recursif(G, f, n, n - 1, 0)

'''
Input :
G : Graphe a analyser
f : Evaluation partielle a analyser
l : liste des sommets numerotes
n : Nombre de sommets
m : numero a attribuer a un sommet 
k : Nombre d'appels recursifs

Output :
0 : Booleen, vrai si la fonction trouve une solution
1 : Une solution gracieuse si la fonction en trouve une
2 : Booleen, vrai si l'algorithme s'arrete car il depasse le seuil
3 : Le nombre d'appels recursifs effectues
'''
def algorithme_backtrack_recursif(G, f, n, m , k):
   if m == 0:
      return True, f, k
   
   seuil = 1000 * max(1.5 * n - 2, 2 * n - 36)
   if k > seuil:
      return False, [], k
   
   # pour tout sommet 
   for vp in range(n):
      if f[vp] != None: # vp est un sommet deja numerote 
         
         iterateur = nx.neighbors(G, vp)
         # iterer pour chaque voisins de vp non numerote
         
         while True:
            try:
               v = next(iterateur)
               if f[v] != None: # Verifie que v (voisin de vp) n'est pas deja numerote 
                  continue

               check = True # Check restera vrai si f(vp) + m est valide

               if f[vp] + m > n - 1:
                  check = False

               for i in range(n):
                  if f[i] == f[vp] + m and i != vp:
                     check = False 

               if check: # Cas ou le label f(vp) + m est valide et pas encore attribue
                  f[v] = f[vp] + m # On attribue f(vp) + m a f(v)
                  return_recursif = algorithme_backtrack_recursif(G, f, n, m - 1, k + 1)
                  k = return_recursif[2]
                  if return_recursif[0]:
                     return return_recursif
                  f[v] = None

               check = True

               if f[vp] - m <= 0:
                  check = False

               for i in range(n):
                  if f[i] == f[vp] - m and i != vp:
                     check = False

               if check: # Cas ou le label f(vp) - m est valide et pas encore utilise
                  f[v] = f[vp] - m
                  return_recursif = algorithme_backtrack_recursif(G, f, n, m - 1, k + 1)
                  k = return_recursif[2]
                  if return_recursif[0]:
                     return return_recursif
                  f[v] = None
            
            except StopIteration:
               break
         
   return False, [], k

'''
Input :
G : Graphe a analyser
f : Evalutation a evaluer
Output : 
Valeur de l'evaluation
'''
def eval(G, f):
   n = nx.number_of_nodes(G)
   if n != len(f):
      return False
   
   if n != nx.number_of_edges(G) + 1:
      return False

   # Faire le set Im(g), qui comporte toutes les différences entre les sommets voisins
   Im_g = set()
   for arete in nx.edges(G):
      delta = abs(f[arete[0]] - f[arete[1]])
      Im_g.add(delta)
   
   somme = 0
   for i in range(1, n):
      if i not in Im_g:
         somme += i
   return somme

'''
Input : 
G : Graphe a analyser

Output :
0 : Booleen, vrai si l'algorithme trouve une evaluation
1 : Solution trouvee par l'algorithme
'''
def algorithme_probabilise(G): 
   n = nx.number_of_nodes(G)

   t = 100.0 # Temperature
   a = 0.995 # Facteur de refroidissement pour la temperature
   
   c = 0 # compteur d'iterations dans un minimum local

   memoireTabu = deque(maxlen=(n//3)) # tabu search
   # file des swap effectues dans les n//3 iterations precedentes
   
   f = [None] * n
   for i in range(n): # Permutation identite
      f[i] = i
   v = eval(G, f) 

   while v != 0:

      """
      Recherche dans n + n//2 permutations de deux elements 
      de f aleatoire celle qui minimise eval.
      Nous partons d'une permutation minimum.
      Si nous trouvons une meilleur permutation
      nous l'admettons comme nouveau minimum.
      """
      xmin, ymin = random.randint(0, n - 1), random.randint(0, n - 1)
      while xmin == ymin: 
         xmin, ymin = random.randint(0, n - 1), random.randint(0, n - 1)
      fmin = f.copy()
      fmin[xmin], fmin[ymin] = f[ymin], f[xmin]
      vmin = eval(G, fmin)

      for i in range(0, n + n//2):
         x, y = random.randint(0, n - 1), random.randint(0, n - 1)
         while x == y:
            x, y = random.randint(0, n - 1), random.randint(0, n - 1)

         f_temp = f.copy()
         f_temp[x], f_temp[y] = f[y], f[x]
         v_temp = eval(G, f_temp)

         if v_temp < vmin: # nouveau minimum
            xmin, ymin = x, y
            fmin = f_temp.copy()
            vmin = v_temp

      """
      xmin et ymin sont les meilleurs elements a permuter
      fmin est cette permutation et vmin est son evaluation
      """

      c += 1
      if (xmin, ymin) not in memoireTabu and (ymin, xmin) not in memoireTabu:
         if v > vmin or random.random() < t/150.0: # amelioration trouvee
            f = fmin.copy()
            memoireTabu.append((xmin, ymin))
            v = vmin #Update v par le minimum
            c = 0
      
      elif vmin == 0:
            f = fmin.copy()
            memoireTabu.append((xmin, ymin))
            v = vmin
            c = 0

      t *= a

      if c == max((n//3), 4): # il faut s'echapper du minimum local
         f_temp = f.copy()
         for i in range(n):
            f_temp[i] = (f[i] + 1)%n # translation de chaque numero
         f = f_temp.copy()
         v = eval(G, f)
         c = 0
         t = 100.0
    
   return True, f

'''
entree : 
G : Graphe a analyser

sortie (sous forme de dictionnaire): 
'Reussi' : Booleen, vrai ssi l'algorithme trouve une evaluation
'Evaluation' : Evaluation trouvee
'Algorithme 2 : Booleen, vrai ssi l'algorithme 2 est appelee
'Seuil' : Booleen, vrai ssi l'algortihme 1 depasse son seuil
'Temps1' : Temps d'excecution de l'algorithme 1
'Temps2' : Temps d'excecution de l'algorithme 2
'TempsTotal' : Temps total d'excecution de l'algorithme 3
''' 
def algorithme_hybride(G):
   if nx.number_of_nodes(G) != nx.number_of_edges(G) + 1 or not nx.is_connected(G):
      print("ERREUR : Graphe donnee non compatible")
      return {
         'Reussi': False,
         'Evaluation': [],
         'Algoritme 2' : False,
         'Seuil': False,
         'Temps1': None,
         'Temps2': None,
         'TempsTotal': None
      }
   debut1 = time.time()
   retour1 = algorithme_backtrack(G)
   delta1 = time.time() - debut1

   if retour1[0]:
      return {
      'Reussi': True,
      'Evaluation' : retour1[1],
      'Algorithme 2': False,
      'Seuil': False,
      'Temps1': delta1,
      'Temps2': None,
      'TempsTotal': delta1
      }   
   debut2 = time.time()
   retour2 = algorithme_probabilise(G)
   delta2 = time.time() - debut2

   if retour2[0]:
      return {
      'Reussi': True,
      'Evaluation' : retour2[1],
      'Algorithme 2': True,
      'Seuil': retour1[2],
      'Temps1': delta1,
      'Temps2': delta2,
      'TempsTotal': delta1 + delta2
      }
   
   return {
      'Reussi': False,
      'Evaluation' : [],
      'Algorithme 2': True,
      'Seuil': retour1[2],
      'Temps1': delta1,
      'Temps2': delta2,
      'TempsTotal': delta1 + delta2
      }