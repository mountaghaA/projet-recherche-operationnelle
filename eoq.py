# -*- coding: utf-8 -*-
"""
Script : eoq.py
Modèle EOQ (Economic Order Quantity)
Objectif : Calculer la quantité optimale de commande pour minimiser les coûts totaux
"""

import math

def calculer_eoq(demande_annuelle, cout_commande, cout_stockage):
    """
    Calcule la quantité économique de commande (EOQ)
    
    Paramètres:
    -----------
    demande_annuelle : float
        Demande annuelle en unités (D)
    cout_commande : float
        Coût de passation d'une commande en euros (S)
    cout_stockage : float
        Coût de possession unitaire annuel en euros (H)
    
    Retour:
    -------
    dict : Résultats du modèle EOQ
    """
    
    # Formule EOQ : Q* = √(2DS/H)
    q_optimal = math.sqrt((2 * demande_annuelle * cout_commande) / cout_stockage)
    
    # Nombre de commandes par an : N* = D/Q*
    nombre_commandes = demande_annuelle / q_optimal
    
    # Intervalle entre commandes en jours : T* = Q*/D × 365
    intervalle_jours = (q_optimal / demande_annuelle) * 365
    
    # Coût total annuel optimal : CT* = (D/Q*)×S + (Q*/2)×H
    cout_commandes = (demande_annuelle / q_optimal) * cout_commande
    cout_possession = (q_optimal / 2) * cout_stockage
    cout_total = cout_commandes + cout_possession
    
    # Stock moyen : Q*/2
    stock_moyen = q_optimal / 2
    
    return {
        'q_optimal': q_optimal,
        'nombre_commandes': nombre_commandes,
        'intervalle_jours': intervalle_jours,
        'cout_total': cout_total,
        'cout_commandes': cout_commandes,
        'cout_possession': cout_possession,
        'stock_moyen': stock_moyen
    }


def calculer_cout_total(demande, cout_cmd, cout_stock, quantite):
    """
    Calcule le coût total pour une quantité de commande donnée
    
    Paramètres:
    -----------
    demande : float
        Demande annuelle
    cout_cmd : float
        Coût de commande
    cout_stock : float
        Coût de stockage
    quantite : float
        Quantité commandée
    
    Retour:
    -------
    float : Coût total annuel
    """
    cout_commandes = (demande / quantite) * cout_cmd
    cout_possession = (quantite / 2) * cout_stock
    return cout_commandes + cout_possession


def comparer_scenarios(demande, cout_cmd, cout_stock, solution_optimale):
    """
    Compare la solution optimale avec d'autres quantités de commande
    
    Paramètres:
    -----------
    demande : float
        Demande annuelle
    cout_cmd : float
        Coût de commande
    cout_stock : float
        Coût de stockage
    solution_optimale : dict
        Solution EOQ optimale
    """
    print("\n" + "="*70)
    print("COMPARAISON AVEC D'AUTRES STRATÉGIES")
    print("="*70)
    
    # Quantités alternatives à tester
    quantites_test = [500, 1000, 1500]
    
    print(f"\n{'Quantité':<15} {'Commandes/an':<15} {'Coût total':<15} {'Différence':<15}")
    print("-"*70)
    
    # Solution optimale
    print(f"{solution_optimale['q_optimal']:<15.0f} "
          f"{solution_optimale['nombre_commandes']:<15.1f} "
          f"{solution_optimale['cout_total']:<15.2f}€ "
          f"{'(OPTIMAL)':<15}")
    
    # Autres scénarios
    for q in quantites_test:
        cout = calculer_cout_total(demande, cout_cmd, cout_stock, q)
        difference = cout - solution_optimale['cout_total']
        pourcent = (difference / solution_optimale['cout_total']) * 100
        nb_cmd = demande / q
        
        print(f"{q:<15.0f} "
              f"{nb_cmd:<15.1f} "
              f"{cout:<15.2f}€ "
              f"+{difference:.2f}€ (+{pourcent:.1f}%)")
    
    print("-"*70)


def afficher_solution(resultats, demande, cout_cmd, cout_stock):
    """
    Affiche les résultats de manière formatée
    
    Paramètres:
    -----------
    resultats : dict
        Résultats du calcul EOQ
    demande : float
        Demande annuelle
    cout_cmd : float
        Coût de commande
    cout_stock : float
        Coût de stockage
    """
    print("\n" + "="*70)
    print("               RÉSULTATS DU MODÈLE EOQ")
    print("="*70)
    
    print("\n📋 PARAMÈTRES DU PROBLÈME :")
    print(f"   • Demande annuelle (D) : {demande:,.0f} unités")
    print(f"   • Coût de commande (S) : {cout_cmd:.2f} €")
    print(f"   • Coût de stockage unitaire annuel (H) : {cout_stock:.2f} €")
    
    print("\n" + "="*70)
    print("✅ SOLUTION OPTIMALE :")
    print("="*70)
    
    print(f"\n   📦 Quantité optimale à commander (Q*) : {resultats['q_optimal']:.0f} unités")
    print(f"   🔄 Nombre de commandes par an (N*) : {resultats['nombre_commandes']:.1f} commandes")
    print(f"   📅 Intervalle entre commandes : {resultats['intervalle_jours']:.1f} jours")
    print(f"   📊 Stock moyen : {resultats['stock_moyen']:.0f} unités")
    
    print("\n" + "="*70)
    print("💰 ANALYSE DES COÛTS :")
    print("="*70)
    
    print(f"\n   • Coût annuel de commande : {resultats['cout_commandes']:.2f} €")
    print(f"   • Coût annuel de possession : {resultats['cout_possession']:.2f} €")
    print(f"   • COÛT TOTAL ANNUEL : {resultats['cout_total']:.2f} €")
    
    print("\n" + "="*70)
    print("📊 INTERPRÉTATION :")
    print("="*70)
    
    print(f"""
   La pharmacie doit commander {resultats['q_optimal']:.0f} unités à chaque 
   approvisionnement, soit environ tous les {resultats['intervalle_jours']:.0f} jours.
   
   Cette stratégie minimise le coût total à {resultats['cout_total']:.2f}€ par an,
   en équilibrant les coûts de commande ({resultats['cout_commandes']:.2f}€) et 
   les coûts de stockage ({resultats['cout_possession']:.2f}€).
   
   Le stock moyen sera de {resultats['stock_moyen']:.0f} unités.
    """)
    
    print("="*70)


def main():
    """
    Fonction principale
    """
    print("\n📦 MODÈLE EOQ - GESTION OPTIMALE DES STOCKS\n")
    
    # DONNÉES DU PROBLÈME
    # Exemple : Pharmacie hospitalière
    demande_annuelle = 10000  # unités par an
    cout_commande = 150       # euros par commande
    cout_stockage = 5         # euros par unité par an
    
    print("Contexte : Approvisionnement d'une pharmacie hospitalière")
    print("Produit : Médicament courant\n")
    
    # Calcul de la solution optimale
    print("🔍 Calcul de la quantité économique de commande...\n")
    resultats = calculer_eoq(demande_annuelle, cout_commande, cout_stockage)
    
    # Affichage de la solution
    afficher_solution(resultats, demande_annuelle, cout_commande, cout_stockage)
    
    # Comparaison avec d'autres stratégies
    comparer_scenarios(demande_annuelle, cout_commande, cout_stockage, resultats)
    
    # Recommandations
    print("\n" + "="*70)
    print("💡 RECOMMANDATIONS :")
    print("="*70)
    print("""
   1. Commander exactement {:.0f} unités à chaque fois
   2. Planifier les commandes tous les {:.0f} jours
   3. Maintenir un stock de sécurité en plus si les délais varient
   4. Revoir les calculs si la demande change significativement
   5. Surveiller les variations des coûts S et H
    """.format(resultats['q_optimal'], resultats['intervalle_jours']))
    print("="*70 + "\n")


if __name__ == "__main__":
    main()