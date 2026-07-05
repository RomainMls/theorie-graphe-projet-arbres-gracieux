# Auteurs
- Malaise Romain
- Renard Baptiste

# Projet de Théorie des Graphes

## Structure du Projet

```
projet/
│
├── src/
│   ├── test_unique.py
│   ├── test_performance.py
│   ├── script_data.py
│   ├── test_sat.py
│   └── modules/
│       └── (algorithmes de graphes)
│
├── data/
│   └── (fichiers de données .g6)
│
├── output/
│   └── (résultats des algorithmes)
│
└── requirements.txt
```

## Prérequis

- Python 3.x
- Bibliothèques listées dans `requirements.txt`

## Installation

1. Créer un environnement virtuel Python :
   ```bash
   python -m venv projet_env
   ```

2. Activer l'environnement virtuel :
   ```bash
   source projet_env/bin/activate
   ```

3. Installer les dépendances :
   ```bash
   pip install -r requirements.txt
   ```

## Scripts Principaux

### `test_unique.py`
- Test des algorithmes sur :
  - Un graphe importé
  - Un graphe généré aléatoirement

### `test_performance.py`
- Évaluation des performances des algorithmes
- Test sur une grande quantité de graphes
- Paramétrable selon le nombre de sommets

### `script_data.py`
- Génération de solutions pour tous les graphes
- Limité aux graphes de 4 à 20 sommets
- Utilise des fichiers .g6

### `test_sat.py`
- BONUS : Test d'un algorithme SAT solver
- Encodage du problème en Forme Normale Conjonctive (FNC)
- Résolution et décodage de la solution
