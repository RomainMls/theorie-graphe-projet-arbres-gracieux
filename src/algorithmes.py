import random
import time

from collections import deque
import networkx as nx

# Parametres

# Coefficient du seuil est un multiplicateur direct du seuil de l'algorithme 1
COEF_SEUIL = 1

'''
Max d'itération que l'algo 2 peut faire.
5000 par défault : bon compromis entre temps et nombre d'arbres gracieux trouvé
Si on veut chercher jusqu'à trouver un arbre gracieux, mettre un plus grand nombre
'''
MAX_ITERATIONS_PROBA = 5000

def verifier_evaluation(G, f):
   n = len(f)
   if n != nx.number_of_nodes(G):
      return False

   for i in range(n):
      if f[i] > n or f[i] < 0:
         return False
      
      for j in range(n):
         if f[i] == f[j] and i != j:
            return False

   liste = [None] * (n-1)
   i = 0

   for arete in G.edges():
      delta = abs(f[arete[0]] - f[arete[1]])
      liste[i] = delta 

      # verifier que delta est unique
      for j in range(n-1):
         if liste[i] == liste[j] and i != j:
            return False
         
      i += 1
         
   return True 

# G : graphe a analyser
def algorithme_backtrack(G):
   n = nx.number_of_nodes(G) # nombre de sommets
   f = [None] * n # evalution vue comme permutation des sommets
   f[nx.center(G)[0]] = 0 # numeroter le centre 0
   l = [nx.center(G)[0]] # liste des sommets deja numerote
   return algorithme_backtrack_recursif(G, f, l, n, n - 1, 0)

'''
entree :
G : Graphe a analyser
f : Evaluation partielle a analyser
l : liste des sommets numerotes
n : Nombre de sommets
k : numero a attribuer a un sommet 
i : Nombre d'appels recursifs

sortie :
0 : Booleen, vrai si la fonction trouve une solution
1 : Une solution gracieuse si la fonction en trouve une
2 : Booleen, vrai si l'algorithme s'arrete car il depasse le seuil
'''
def algorithme_backtrack_recursif(G, f, l, n, k ,i):
   if k == 0:
      return True, f, False, i
   
   seuil = COEF_SEUIL * max(100, (n-18) * 1000)
   if i > seuil and seuil != 0: 
      return False, [], True, i
   
   for s1 in l: # iteration sur chaque sommet deja numerote
      iterateur = nx.neighbors(G, s1) # iterateur des voisins de s1
      while True:
         try:
            s2 = next(iterateur) # s2 est un sommet voisin de s1
            if f[s2] != None: # s2 n'est pas deja numerote 
               continue

            check = True # regardons si f[s1] + k est un numero atribuable
            if f[s1] + k > n -1 : # depasse-t-il les bornes ?
               check = False
            for j in range(n): # est-il deja atribue 
               if f[j] == f[s1] + k and j != s1:
                  check = False

            if check: # le numero f[s1] + k est valide alors on essaye de l'atribuer au sommet s2
               f[s2] = f[s1] + k
               l.append(s2)
               return_recursif = algorithme_backtrack_recursif(G, f, l, n, k - 1, i + 1)
               i = return_recursif[3]
               if return_recursif[0]:
                  return return_recursif
               else:
                  f[s2] = None
                  l.remove(s2)
                  continue

            check = True # regardons si f[s1] - k est un numero atribuable
            if f[s1] - k < 0: # est-il positif ?
               check = False
            for j in range(n): # est-il deja atribue 
               if f[j] == f[s1] - k and j != s1:
                  check = False

            if check: # le numero f[s1] - k est valide alors on essaye de l'atribuer au sommet s2
               f[s2] = f[s1] - k
               l.append(s2)
               return_recursif = algorithme_backtrack_recursif(G, f, l, n, k - 1, i + 1)
               i = return_recursif[3]
               if return_recursif[0]:
                  return return_recursif
               else:
                  f[s2] = None
                  l.remove(s2)
                  continue
            
         except StopIteration:
            break
        
   return False, [], False, i

def eval(G, f):
   n = nx.number_of_nodes(G)
   if n != len(f):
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
entree : 
G : Graphe a analyser

sortie :
0 : Booleen, vrai si l'algorithme trouve une evaluation
1 : Solution trouvee par l'algorithme
'''
def algorithme_probabilise(G):  
   t = 100.0 # Temperature
   a = 0.999 # Facteur de refroidissement pour la temperature
   nb_iterations = 0
   n = nx.number_of_nodes(G)

   f = [None] * n
   for i in range(n): #Permutation identite : le sommet 0 a le label 0, le sommet 1 a le label 1, ...
      f[i] = n - 1 - i
   
   f_copie = f.copy() #Copie pour effectuer les permutations temporaires

   v = eval(G, f)

   memoireSwaps = deque(maxlen=(n//3) + 1)

   while v != 0 and nb_iterations <= MAX_ITERATIONS_PROBA:

      # x,y sont des sommets
      # dans f se trouvent leur label
      liste_paires_sommets = []
      for i in range(0, 2 * n): #Choisir aleatoirement 2n paires de sommets
         x, y = random.randint(0, n - 1),random.randint(0, n - 1)
         liste_paires_sommets.append((x,y))

      #Pour toutes les paires de sommets x,y on permute, on évalue, on sauvegarde la permutation et son évaluation
      vp_liste = []
      for (x,y) in liste_paires_sommets:
         #Swap f(x) et f(y)
         f_copie[x] = f[y]
         f_copie[y] = f[x]

         vp = eval(G, f_copie)
         vp_liste.append([vp, (x,y)])

         #Remettre la copie à son état d'origine
         f_copie[x] = f[x]
         f_copie[y] = f[y]

      #Prendre la paire qui minimise Eval
      pire_somme = 0
      for i in range(n):
         pire_somme += i

      vpMin = [pire_somme, (0, 0)]
      for element in vp_liste:
         if element[0] <= vpMin[0]:
            vpMin = [element[0], element[1]]
      #On a la paire de sommets qui minimise eval dans vpMin sous la forme [Eval, (x,y)]

      swapAvant = False
      if (f[vpMin[1][0]], f[vpMin[1][1]]) in memoireSwaps or (f[vpMin[1][1]], f[vpMin[1][0]]) in memoireSwaps:
         swapAvant = True

      if not swapAvant:
         if v > vpMin[0] or random.random() < t/150.0:
            f[vpMin[1][0]] = f_copie[vpMin[1][1]] #Swap f(x) et f(y)
            f[vpMin[1][1]] = f_copie[vpMin[1][0]]
            memoireSwaps.append((f[vpMin[1][0]], f[vpMin[1][1]]))
            v = vpMin[0] #Update v par le minimum
            
      elif vpMin[0] == 0:
            f[vpMin[1][0]] = f_copie[vpMin[1][1]] #Swap f(x) et f(y)
            f[vpMin[1][1]] = f_copie[vpMin[1][0]]
            memoireSwaps.append((f[vpMin[1][0]], f[vpMin[1][1]]))
            v = vpMin[0]
      t *= a
      f_copie = f.copy()
      nb_iterations += 1

      if nb_iterations % 250 == 0:
         t = 100.0

   if nb_iterations > MAX_ITERATIONS_PROBA:
      return False, f
   return True, f

def algo2(G):
   t = 100.0 # Temperature
   a = 0.999 # Facteur de refroidissement pour la temperature
   nb_iterations = 0
   n = nx.number_of_nodes(G)

   f = [None] * n
   for i in range(n): #Permutation identite : le sommet 0 a le label 0, le sommet 1 a le label 1, ...
      f[i] = n - 1 - i

   perm_min = f.copy() # permutations temporaire minimisant eval

   memoireTabou = deque(maxlen=(n//3)) # FIFO des permutations minimum obtenues

   v = eval(G, f)
   
   while v != 0 and nb_iterations <= MAX_ITERATIONS_PROBA:
      perm_min = f.copy()
      perm_temp = f.copy() 
      # perm_min = perm_temp = f

      x1, y1 = random.randint(0, n - 1),random.randint(0, n - 1)
      perm_min[x1] = f[y1]
      perm_min[y1] = f[x1]
      eval_min = eval(G, perm_min)

      for i in range(2 * n):
         perm_temp = f.copy()
         x2, y2 = random.randint(0, n - 1),random.randint(0, n - 1)
         perm_temp[x2] = f[y2]
         perm_temp[y2] = f[x2]
         if eval(G, perm_temp) < eval_min:
            x1, y1 = x2, y2
            perm_min = perm_temp.copy()

      # verifier que perm minimum n'a pas deja ete parcourue recemment
      if perm_min in memoireTabou:
         continue
      
      if eval_min < v or random.random() < t/150.0:
         print(eval_min)
         v = eval_min
         f[x2] = f[y2]
         f[y2] = f[x2]
         memoireTabou.append(f)

      if eval_min == 0:
         return True, perm_min
      
      t *= a
      nb_iterations += 1
      if not nb_iterations % 150:
         t = 100.0
   
   if nb_iterations > MAX_ITERATIONS_PROBA:
      return False, f
   return True, f

'''
entree : 
G : Graphe a analyser

sortie : 
0 : Booleen, vrai ssi l'algorithme trouve une evaluation
1 : Evaluation trouvee
2 : Booleen, vrai ssi l'algorithme 2 est appelee
3 : Booleen, vrai ssi l'algortihme 1 depasse son seuil
4 : Temps d'excecution de l'algorithme 1
5 : Temps d'excecution de l'algorithme 2
''' 
def algorithme_hybride(G):
   debut1 = time.time()
   retour1 = algorithme_backtrack(G)
   delta1 = time.time() - debut1
   if retour1[0]:
      return True, retour1[1], False, False, delta1, 0
   debut2 = time.time()
   retour2 = algo2(G)
   delta2 = time.time() - debut2
   if retour2[0]:
      return True, retour2[1], True, retour1[2], delta1, delta2
   return False, [], True, retour1[2], delta1, delta2 