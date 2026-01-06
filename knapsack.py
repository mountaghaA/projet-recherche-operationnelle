# -*- coding: utf-8 -*-
"""
Script : knapsack.py
Problème du Sac à Dos (Knapsack Problem)
Objectif : Maximiser la valeur totale des objets sélectionnés sans dépasser la capacité
"""

from pulp import *

def resoudre_knapsack(objets, capacite):
    """
    Résout le problème du sac à dos en utilisant la programmation linéaire
    
    Paramètres:
    -----------
    objets : list of dict
        Liste des objets avec 'nom', 'poids' et 'valeur'
    capacite : float
        Capacité maximale du sac
    
    Retour:
    -------
    dict : Solution optimale avec objets sélectionnés et valeur totale
    """
    
    # Création du problème d'optimisation (maximisation)
    prob = LpProblem("Probleme_Sac_a_Dos", LpMaximize)
    
    # Variables de décision : x[i] = 1 si objet i est sélectionné, 0 sinon
    x = {}
    for i, obj in enumerate(objets):
        x[i] = LpVariable(f"x_{obj['nom']}", cat='Binary')
    
    # Fonction objectif : maximiser la valeur totale
    prob += lpSum([objets[i]['valeur'] * x[i] for i in range(len(objets))]), "Valeur_Totale"
    
    # Contrainte : le poids total ne doit pas dépasser la capacité
    prob += lpSum([objets[i]['poids'] * x[i] for i in range(len(objets))]) <= capacite, "Contrainte_Capacite"
    
    # Résolution
    prob.solve(PULP_CBC_CMD(msg=0))  # msg=0 pour désactiver les messages de sortie
    
    # Extraction des résultats
    objets_selectionnes = []
    valeur_totale = 0
    poids_total = 0
    
    for i in range(len(objets)):
        if x[i].varValue == 1:
            objets_selectionnes.append(objets[i])
            valeur_totale += objets[i]['valeur']
            poids_total += objets[i]['poids']
    
    return {
        'objets_selectionnes': objets_selectionnes,
        'valeur_totale': valeur_totale,
        'poids_total': poids_total,
        'statut': LpStatus[prob.status]
    }


def afficher_solution(solution, capacite):
    """
    Affiche la solution de manière formatée
    
    Paramètres:
    -----------
    solution : dict
        Résultat retourné par resoudre_knapsack()
    capacite : float
        Capacité du sac
    """
    print("\n" + "="*60)
    print("        SOLUTION DU PROBLÈME DU SAC À DOS")
    print("="*60)
    
    print(f"\nStatut de la résolution : {solution['statut']}")
    print(f"\nCapacité du sac : {capacite} k€")
    print(f"Poids total utilisé : {solution['poids_total']} k€")
    print(f"Capacité restante : {capacite - solution['poids_total']} k€")
    
    print(f"\n{'='*60}")
    print("OBJETS SÉLECTIONNÉS :")
    print(f"{'='*60}")
    print(f"{'Nom':<10} {'Poids (k€)':<15} {'Valeur (k€)':<15} {'Ratio':<10}")
    print("-"*60)
    
    for obj in solution['objets_selectionnes']:
        ratio = obj['valeur'] / obj['poids']
        print(f"{obj['nom']:<10} {obj['poids']:<15} {obj['valeur']:<15} {ratio:<10.2f}")
    
    print("-"*60)
    print(f"{'TOTAL':<10} {solution['poids_total']:<15} {solution['valeur_totale']:<15}")
    print("="*60)
    
    print(f"\n VALEUR MAXIMALE OBTENUE : {solution['valeur_totale']} k€")
    print(f"   Investissement : {solution['poids_total']} k€")
    print(f"   Bénéfice net : {solution['valeur_totale'] - solution['poids_total']} k€")
    print(f"   ROI : {((solution['valeur_totale'] / solution['poids_total']) - 1) * 100:.1f}%")
    print("="*60 + "\n")


def main():
    """
    Fonction principale
    """
    print("\n PROBLÈME DU SAC À DOS - SÉLECTION DE PROJETS\n")
    
    # DONNÉES DU PROBLÈME
    # Budget disponible (capacité du sac)
    capacite = 15  # en milliers d'euros
    
    # Liste des projets disponibles
    # Chaque projet a un coût (poids) et un bénéfice attendu (valeur)
    objets = [
        {"nom": "A", "poids": 6, "valeur": 12},
        {"nom": "B", "poids": 5, "valeur": 8},
        {"nom": "C", "poids": 7, "valeur": 15},
        {"nom": "D", "poids": 3, "valeur": 5},
    ]
    
    # Affichage des données d'entrée
    print(f"Budget disponible : {capacite} k€\n")
    print("Projets disponibles :")
    print(f"{'Nom':<10} {'Coût (k€)':<15} {'Bénéfice (k€)':<15} {'Ratio V/P':<10}")
    print("-"*60)
    for obj in objets:
        ratio = obj['valeur'] / obj['poids']
        print(f"{obj['nom']:<10} {obj['poids']:<15} {obj['valeur']:<15} {ratio:<10.2f}")
    print("-"*60)
    
    # Résolution du problème
    print("\n🔍 Résolution en cours...")
    solution = resoudre_knapsack(objets, capacite)
    
    # Affichage de la solution
    afficher_solution(solution, capacite)
    
    # Analyse complémentaire
    print("\n📊 ANALYSE :")
    print(f"Nombre de projets disponibles : {len(objets)}")
    print(f"Nombre de projets sélectionnés : {len(solution['objets_selectionnes'])}")
    print(f"Taux d'utilisation du budget : {(solution['poids_total']/capacite)*100:.1f}%")
    
    # Calcul des projets non sélectionnés
    noms_selectionnes = [obj['nom'] for obj in solution['objets_selectionnes']]
    projets_rejetes = [obj for obj in objets if obj['nom'] not in noms_selectionnes]
    
    if projets_rejetes:
        print("\n Projets non sélectionnés :")
        for obj in projets_rejetes:
            print(f"   - Projet {obj['nom']} : aurait coûté {obj['poids']} k€ pour {obj['valeur']} k€")


if __name__ == "__main__":
    main()