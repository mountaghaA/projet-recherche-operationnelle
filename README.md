#  **Projet Recherche Opérationnelle**

## **Description du projet**

Ce projet académique explore quatre problèmes classiques de recherche opérationnelle en les appliquant à des contextes réels. L'objectif est de démontrer comment les méthodes d'optimisation mathématique peuvent améliorer la prise de décision dans des domaines variés : gestion de projets, logistique, production industrielle et services de santé.

Chaque problème est modélisé, résolu et analysé à l'aide de Python et de ses bibliothèques d'optimisation.

---

##  **Sujets traités**

### **1\.  Problème du Sac à Dos (Knapsack)**

* **Contexte :** Sélection optimale de projets d'investissement avec un budget limité  
* **Objectif :** Maximiser la valeur totale tout en respectant une contrainte de capacité  
* **Méthode :** Programmation dynamique / Programmation linéaire en nombres entiers

### **2\.  Modèle EOQ (Economic Order Quantity)**

* **Contexte :** Gestion des stocks dans une pharmacie hospitalière  
* **Objectif :** Déterminer la quantité optimale de commande pour minimiser les coûts totaux  
* **Méthode :** Formule analytique de Wilson

### **3\.  Problème de Blending (Mélange optimal)**

* **Contexte :** Fabrication d'aliments pour animaux  
* **Objectif :** Composer un mélange à coût minimal respectant des contraintes nutritionnelles  
* **Méthode :** Programmation linéaire

### **4\.  Files d'Attente \- Modèle M/M/c**

* **Contexte :** Dimensionnement d'un service de consultation hospitalier  
* **Objectif :** Optimiser le nombre de médecins pour équilibrer qualité de service et coûts  
* **Méthode :** Théorie des files d'attente (formules de Kendall)

---

##  **Outils utilisés**

### **Langages et environnement**

* **Python 3.8+** : Langage principal de développement  
* **Jupyter Notebook** : Documentation interactive du code

### **Bibliothèques Python**

* **PuLP** : Résolution de problèmes de programmation linéaire (Knapsack, Blending)  
* **NumPy** : Calculs numériques et opérations matricielles  
* **Matplotlib** : Visualisation graphique des résultats  
* **SciPy** : Fonctions mathématiques avancées  
* **math** : Fonctions mathématiques de base (racine carrée pour EOQ)

### **Outils complémentaires**

* **Excel / Google Sheets** : Validation manuelle des calculs  
* **Git / GitHub** : Gestion de version du code

---

##  **Organisation des fichiers**

projet-recherche-operationnelle/

│

├── README.md                    \# Ce fichier

├── rapport.pdf                  \# Rapport académique complet (4-8 pages)

├── presentation.pdf             \# Présentation PowerPoint (10 slides)

│

├── scripts/                     \# Scripts Python

│   ├── knapsack.py             \# Problème du sac à dos

│   ├── eoq.py                  \# Modèle EOQ

│   ├── blending.py             \# Problème de blending

│   └── files\_hopital.py        \# Files d'attente M/M/c

│

├── data/                        \# Données d'entrée (optionnel)

│   ├── projets.csv

│   └── ingredients.csv

│

├── results/                     \# Résultats et graphiques

│   ├── knapsack\_solution.txt

│   ├── eoq\_analysis.png

│   ├── blending\_results.txt

│   └── queue\_comparison.png

│

└── notebooks/                   \# Jupyter Notebooks (optionnel)

    └── analyse\_complete.ipynb

---

##  **Instructions d'exécution**

### **Prérequis**

**Installer Python 3.8 ou supérieur**

 python \--version

1. 

**Installer les bibliothèques requises**

 pip install pulp numpy matplotlib scipy

2. 

### **Exécution des scripts**

#### **1\. Problème du Sac à Dos**

cd scripts

python knapsack.py

**Sortie attendue :** Affichage des objets sélectionnés et de la valeur maximale

#### **2\. Modèle EOQ**

python eoq.py

**Sortie attendue :** Quantité optimale de commande, nombre de commandes annuelles, coût total

#### **3\. Problème de Blending**

python blending.py

**Sortie attendue :** Quantités optimales de chaque ingrédient et coût minimal

#### **4\. Files d'Attente**

python files\_hopital.py

**Sortie attendue :** Temps d'attente moyen, longueur de file, taux d'utilisation

### **Modification des paramètres**

Chaque script contient des variables modifiables en début de fichier :

\# Exemple pour knapsack.py

capacite \= 15  \# Capacité du sac (budget)

objets \= \[

    {"nom": "A", "poids": 6, "valeur": 12},

    {"nom": "B", "poids": 5, "valeur": 8},

    \# Ajoutez vos propres objets ici

\]

---

##  **Résultats principaux**

### **Knapsack**

* **Solution optimale :** Projets A \+ C  
* **Investissement :** 13 000 €  
* **Bénéfice :** 27 000 €

### **EOQ**

* **Quantité optimale :** 775 unités  
* **Fréquence :** Tous les 28 jours  
* **Économie :** 377 €/an (9% de réduction)

### **Blending**

* **Composition :** 66,67% maïs \+ 33,33% soja  
* **Coût :** 40 € pour 100 kg  
* **Contraintes :** Toutes respectées

### **Files d'attente**

* **Configuration optimale :** 3 médecins  
* **Temps d'attente :** 4 minutes en moyenne  
* **Taux d'utilisation :** 80%

---

## **Documentation**

### **Rapport académique**

Le rapport complet (`rapport.pdf`) contient :

* Introduction théorique à la recherche opérationnelle  
* Formulation mathématique de chaque problème  
* Résolution détaillée avec exemples numériques  
* Analyse critique des résultats  
* Discussion sur les limites et extensions possibles

### **Présentation**

La présentation (`presentation.pdf`) résume les points clés en 10 diapositives pour une exposition orale de 10-15 minutes.

---

## **🔧 Dépannage**

### **Erreur : Module 'pulp' not found**

pip install pulp

### **Erreur : Permission denied**

Sur Linux/Mac, utilisez :

python3 knapsack.py

### **Problème d'encodage**

Si vous rencontrez des erreurs d'affichage des caractères spéciaux, ajoutez en début de script :

\# \-\*- coding: utf-8 \-\*-

---

**Dernière mise à jour :** Janvier 2026

