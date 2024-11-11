import csv
import numpy as np
from matplotlib import pyplot as plt

def print_resume(observation):
   print("resume en ms : ")
   print("Nombre d'observation : ", len(observation))
   print("Moyenne : ", 1000 * np.mean(observation))
   print("Medianne : ", 1000 * np.median(observation))
   print("Minimum", 1000 * np.min(observation))
   print("Q1 : ", 1000 * np.percentile(observation, 25))
   print("Q3 : ", 1000 * np.percentile(observation, 75))
   print("Max : ", 1000 * np.max(observation))

def print_statistiques_data(data):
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

   print("Pourcentage de reussite de l'algorithme 1 : ", 100 * len(var1)/nombreGraphes)
   print("Pourcentage d'incapacite de l'algorithme 1 : ", 100 * len(var2)/nombreGraphes)
   print("Pourcentage de depassement du seuil de l'algorithme 1 : ", 100 * len(var3)/nombreGraphes)
   print()

   if len(var4) + len(var5) :
      print("Pourcentage de reussite de l'algorithme 2 : ", 100 * len(var4)/(len(var4)+len(var5)))

   print("Algorithme 1")
   print()

   print("Reussi")
   if len(var1) :
      print_resume(var1)
   else :
      print("Liste vide")
   print()

   print("Ne peut pas resoudre")
   if len(var2) :
      print_resume(var2)
   else :
      print("Liste vide")
   print()

   print("Depasse le seuil")
   if len(var3) :
      print_resume(var3)
   else :
      print("Liste vide")
   print()

   plt.boxplot([var1, var2, var3], labels=['Reussi', 'Ne peut pas resoudre', 'Depasse le seuil'])
   plt.title("Temps d excecution de l'algorithme 1")
   plt.ylabel('Temps en secondes')
   plt.show()

   print("Algorithme 2")
   print()

   print("Reussi")
   if len(var4) :
      print_resume(var4)
   else :
      print("Liste vide")
   print()

   print("Depasse le nombre maximum d'iterations")
   if len(var5) :
      print_resume(var5)
   else :
      print("Liste vide")
   print()

   plt.boxplot([var4, var5], labels=['Reussi', "Depasse le nombre maximum d'iterations"])
   plt.title("Temps d excecution de l'algorithme 2")
   plt.ylabel('Temps en secondes')    
   plt.show()

def enregistrer_donnees(data):
   with open('output_data.csv', mode='w', newline='') as file:
      writer = csv.writer(file)
      writer.writerow(['Reussi', 'Algorithme 2', 'Seuil', 'Temps1', 'Temps2', 'Temps3'])
      for obs in data:
         writer.writerow([
            obs['Reussi'],
            obs['Algorithme 2'],
            obs['Seuil'],
            obs['Temps1'],
            obs['Temps2'],
            obs['Temps3']
        ])
         
def print_statistiques_data_algorithme2(data):
   '''
   Statistiques interessantes a etudier : 

      - Pourcentage de reussite
      - Temps d'excecution en cas de reussite
      - Temps d'excecution en cas d'echec
   '''
   nombreGraphes = len(data)
   var1 = [obs['Temps'] for obs in data if obs['Reussi']]
   var2 = [obs['Temps'] for obs in data if not obs['Reussi']]

   print("Pourcentage de reussite de l'algorithme : ", 100 * len(var1)/nombreGraphes)
   print()

   print("Cas de reussite")
   if len(var1) :
      print_resume(var1)
   else :
      print("Liste vide")
   print()

   print("Cas d'echec")
   if len(var2) :
      print_resume(var2)
   else :
      print("Liste vide")
   print()

   plt.boxplot([var1, var2], labels=['Reussi', 'Echec'])
   plt.title("Temps d excecution de l'algorithme")
   plt.ylabel('Temps en secondes')
   plt.show()