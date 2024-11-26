import numpy as np
from matplotlib import pyplot as plt

def ecrire_resume(observation, file):
   print("Resume en ms : ", file=file)
   print("Nombre d'observation : ", len(observation), file=file)
   print("Moyenne : ", 1000 * np.mean(observation), file=file)
   print("Medianne : ", 1000 * np.median(observation), file=file)
   print("Minimum", 1000 * np.min(observation), file=file)
   print("Q1 : ", 1000 * np.percentile(observation, 25), file=file)
   print("Q3 : ", 1000 * np.percentile(observation, 75), file=file)
   print("Max : ", 1000 * np.max(observation), file=file)

'''
Ecrit dans un fichier les statistiques et boites a moustaches
Input : 
data  : liste d'observations de l'algorithme 3
nomFichier : Nom du fichier
Outpu'''
def ecrire_data(data, nomFichier):
   '''
   Statistiques interessantes a etudier : 

      a) Pourcentages d'excecution :
         1. Pourcentage de reussite de l'algorithme 1
         2. Pourcentage de d'incapacite de l'algorithme 1
         3. Pourcentage de depassement du seuil de l'algorithme 1
   
         4. Pourentage de reussite de l'algorithme 2

      b) Temps d'excecution en fonction du resultat obtenu
         (boites a moustache et variables statistiques)
            1. Algorithme 1 lorsqu'il trouve une solution
            2. Algorithme 1 lorsqu'il n'est pas capable de trouver une solution
            3. Algorithme 1 lorsqu'il atteint son seuil d'appels recursifs
   
         4. Algorithme 2 lorsqu'il trouve une solution
         5. Algorithme 2 lorsqu'il depasse son nombre maximum d'iterations
   '''
   nombreGraphes = len(data)
   var1 = [obs['Temps1'] for obs in data if obs['Reussi'] and not obs['Algorithme 2']]
   var2 = [obs['Temps1'] for obs in data if obs['Algorithme 2'] and not obs['Seuil']]
   var3 = [obs['Temps1'] for obs in data if obs['Algorithme 2'] and obs['Seuil']]

   var4 = [obs['Temps2'] for obs in data if obs['Algorithme 2'] and obs['Reussi']]
   var5 = [obs['Temps2'] for obs in data if obs['Algorithme 2'] and not obs['Reussi']]
   tempsTotal = 0
   for obs in data:
      tempsTotal += obs['TempsTotal']

   with open(nomFichier+".txt", "w") as file: 
      print("Temps d'excecution total : ", tempsTotal, file=file)
      print("Pourcentage de reussite de l'algorithme 1 : ", 100 * len(var1)/nombreGraphes, file=file)
      print("Pourcentage d'incapacite de l'algorithme 1 : ", 100 * len(var2)/nombreGraphes, file=file)
      print("Pourcentage de depassement du seuil de l'algorithme 1 : ", 100 * len(var3)/nombreGraphes, file=file)
      print(file=file)

      if len(var4) + len(var5) :
         print("Pourcentage de reussite de l'algorithme 2 : ", 100 * len(var4)/(len(var4)+len(var5)), file=file)

      print("Algorithme 1", file=file)
      print(file=file)

      print("Reussi", file=file)
      if len(var1) :
         ecrire_resume(var1, file=file)
      else :
         print("Liste vide", file=file)
      print(file=file)

      print("Ne peut pas resoudre", file=file)
      if len(var2) :
         ecrire_resume(var2, file=file)
      else :
         print("Liste vide", file=file)
      print(file=file)

      print("Depasse le seuil", file=file)
      if len(var3) :
         ecrire_resume(var3, file=file)
      else :
         print("Liste vide", file=file)
      print(file=file)

      print("Algorithme 2", file=file)
      print(file=file)

      print("Reussi", file=file)
      if len(var4) :
         ecrire_resume(var4, file=file)
      else :
         print("Liste vide", file=file)
      print(file=file)

      print("Depasse le nombre maximum d'iterations", file=file)
      if len(var5) :
         ecrire_resume(var5)
      else :
         print("Liste vide", file=file)
      print(file=file)

   if var1 or var2 or var3:
      plt.boxplot([var1, var2, var3], labels=['Reussi', 'Ne peut pas resoudre', 'Depasse le seuil'])
      plt.title("Temps d excecution de l'algorithme 1")
      plt.ylabel('Temps en secondes')
      plt.savefig(nomFichier+"_graphe_1.png", format="png")
      plt.clf()

   if var4 or var5:
      plt.boxplot([var4, var5], labels=['Reussi', "Depasse le nombre maximum d'iterations"])
      plt.title("Temps d excecution de l'algorithme 2")
      plt.ylabel('Temps en secondes')    
      plt.savefig(nomFichier+"_graphe_2.png", format="png")

def print_observation(observation):
   if not observation['Algorithme 2']:
      print("Solution trouvee par l'algorithme 1")
      print("Temps d'excecution : ", observation['Temps1'])

   else :
      print("Solution trouvee par l'algorithme 1")
      if observation['Seuil']:
         print("Seuil de l'algortihme 1 dépassé")
      else :
         print("Echec de l'algorithme 1")
      print("Temps d'excecution de l'algorithme 1 : ", observation['Temps1'])
      print("Temps d'excecution de l'algorithme 2 : ", observation['Temps2'])
      print("Temps d'excecution total : ", observation['TempsTotal'])