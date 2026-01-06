# -*- coding: utf-8 -*-
"""
Script : files_hopital.py
Modèle de Files d'Attente M/M/c
Objectif : Modéliser un système de files d'attente avec c serveurs en parallèle
Application : Service de consultation hospitalier
"""

import math

def factorielle(n):
    """Calcule la factorielle de n"""
    if n <= 1:
        return 1
    return math.factorial(n)


def calculer_P0(lambda_arr, mu_serv, c):
    """
    Calcule la probabilité que le système soit vide (P0)
    
    Paramètres:
    -----------
    lambda_arr : float
        Taux d'arrivée (patients/heure)
    mu_serv : float
        Taux de service par serveur (patients/heure/serveur)
    c : int
        Nombre de serveurs
    
    Retour:
    -------
    float : Probabilité P0
    """
    rho = lambda_arr / (c * mu_serv)
    lambda_sur_mu = lambda_arr / mu_serv
    
    # Première somme : Σ(λ/μ)^n / n! pour n=0 à c-1
    somme1 = sum([pow(lambda_sur_mu, n) / factorielle(n) for n in range(c)])
    
    # Deuxième terme : (λ/μ)^c / (c! × (1-ρ))
    terme2 = pow(lambda_sur_mu, c) / (factorielle(c) * (1 - rho))
    
    # P0 = 1 / (somme1 + terme2)
    P0 = 1 / (somme1 + terme2)
    
    return P0


def calculer_MMc(lambda_arr, mu_serv, c):
    """
    Calcule les indicateurs de performance d'un système M/M/c
    
    Paramètres:
    -----------
    lambda_arr : float
        Taux d'arrivée (patients/heure)
    mu_serv : float
        Taux de service par serveur (patients/heure/serveur)
    c : int
        Nombre de serveurs
    
    Retour:
    -------
    dict : Indicateurs de performance du système
    """
    
    # Vérification de la stabilité du système
    rho = lambda_arr / (c * mu_serv)
    
    if rho >= 1:
        return {
            'stable': False,
            'rho': rho,
            'message': f"Système instable ! ρ = {rho:.2f} ≥ 1"
        }
    
    # Calcul de P0
    P0 = calculer_P0(lambda_arr, mu_serv, c)
    
    # Longueur moyenne de la file d'attente (Lq)
    lambda_sur_mu = lambda_arr / mu_serv
    numerateur = P0 * pow(lambda_sur_mu, c) * rho
    denominateur = factorielle(c) * pow(1 - rho, 2)
    Lq = numerateur / denominateur
    
    # Nombre moyen de clients dans le système (L)
    L = Lq + (lambda_arr / mu_serv)
    
    # Temps moyen d'attente dans la file (Wq) en heures
    Wq = Lq / lambda_arr
    
    # Temps moyen dans le système (W) en heures
    W = Wq + (1 / mu_serv)
    
    # Probabilité qu'un client attende (Prob d'avoir c clients ou plus)
    prob_attente = (P0 * pow(lambda_sur_mu, c)) / (factorielle(c) * (1 - rho))
    
    # Nombre moyen de serveurs occupés
    serveurs_occupes = lambda_arr / mu_serv
    
    return {
        'stable': True,
        'rho': rho,
        'P0': P0,
        'Lq': Lq,
        'L': L,
        'Wq': Wq,
        'W': W,
        'Wq_minutes': Wq * 60,
        'W_minutes': W * 60,
        'prob_attente': prob_attente,
        'serveurs_occupes': serveurs_occupes,
        'taux_utilisation': (serveurs_occupes / c) * 100
    }


def afficher_resultats(resultats, lambda_arr, mu_serv, c):
    """
    Affiche les résultats de manière formatée
    
    Paramètres:
    -----------
    resultats : dict
        Résultats du modèle M/M/c
    lambda_arr : float
        Taux d'arrivée
    mu_serv : float
        Taux de service
    c : int
        Nombre de serveurs
    """
    print("\n" + "="*80)
    print(f"           RÉSULTATS DU MODÈLE M/M/{c}")
    print("="*80)
    
    print("\n📋 PARAMÈTRES DU SYSTÈME :")
    print(f"   • Taux d'arrivée (λ) : {lambda_arr} patients/heure")
    print(f"   • Taux de service par médecin (μ) : {mu_serv} patients/heure")
    print(f"   • Nombre de médecins (c) : {c}")
    
    if not resultats['stable']:
        print("\n" + "="*80)
        print("❌ SYSTÈME INSTABLE !")
        print("="*80)
        print(f"\n{resultats['message']}")
        print("\nLe taux d'arrivée dépasse la capacité de service totale.")
        print("La file d'attente croît indéfiniment !")
        print(f"\nCapacité de service totale : {c * mu_serv} patients/heure")
        print(f"Taux d'arrivée : {lambda_arr} patients/heure")
        print(f"\nIl faut au minimum {math.ceil(lambda_arr / mu_serv)} médecins pour stabiliser le système.")
        print("="*80 + "\n")
        return
    
    print("\n" + "="*80)
    print("✅ SYSTÈME STABLE")
    print("="*80)
    
    print(f"\n   • Taux d'utilisation (ρ) : {resultats['rho']:.2%}")
    print(f"   • Probabilité système vide (P₀) : {resultats['P0']:.4f}")
    print(f"   • Probabilité d'attente : {resultats['prob_attente']:.2%}")
    
    print("\n" + "="*80)
    print("👥 INDICATEURS DE FILE D'ATTENTE :")
    print("="*80)
    
    print(f"\n   • Longueur moyenne de la file (Lq) : {resultats['Lq']:.2f} patients")
    print(f"   • Nombre moyen dans le système (L) : {resultats['L']:.2f} patients")
    print(f"   • Temps moyen d'attente (Wq) : {resultats['Wq_minutes']:.2f} minutes")
    print(f"   • Temps moyen dans le système (W) : {resultats['W_minutes']:.2f} minutes")
    
    print("\n" + "="*80)
    print("👨‍⚕️ UTILISATION DES MÉDECINS :")
    print("="*80)
    
    print(f"\n   • Nombre moyen de médecins occupés : {resultats['serveurs_occupes']:.2f} sur {c}")
    print(f"   • Taux d'utilisation : {resultats['taux_utilisation']:.1f}%")
    print(f"   • Nombre moyen de médecins libres : {c - resultats['serveurs_occupes']:.2f}")
    
    print("\n" + "="*80)
    print("📊 INTERPRÉTATION :")
    print("="*80)
    
    if resultats['taux_utilisation'] > 90:
        print("\n   ⚠️  ATTENTION : Taux d'utilisation très élevé !")
        print("       Le système est proche de la saturation.")
        print("       Envisager d'ajouter un médecin supplémentaire.")
    elif resultats['taux_utilisation'] < 50:
        print("\n   ℹ️  Taux d'utilisation faible.")
        print("       Les médecins sont sous-utilisés.")
        print("       Possibilité de réduire le nombre de médecins.")
    else:
        print("\n   ✅ Taux d'utilisation optimal (entre 50% et 90%).")
        print("       Bon équilibre entre qualité de service et coût.")
    
    if resultats['Wq_minutes'] > 15:
        print(f"\n   ⚠️  Temps d'attente élevé ({resultats['Wq_minutes']:.1f} minutes).")
        print("       Les patients risquent d'être insatisfaits.")
    elif resultats['Wq_minutes'] < 5:
        print(f"\n   ✅ Temps d'attente très court ({resultats['Wq_minutes']:.1f} minutes).")
        print("       Excellente qualité de service.")
    else:
        print(f"\n   ✅ Temps d'attente acceptable ({resultats['Wq_minutes']:.1f} minutes).")
    
    print("\n" + "="*80)


def comparer_configurations(lambda_arr, mu_serv, c_min, c_max):
    """
    Compare différentes configurations (nombre de serveurs)
    
    Paramètres:
    -----------
    lambda_arr : float
        Taux d'arrivée
    mu_serv : float
        Taux de service
    c_min : int
        Nombre minimum de serveurs à tester
    c_max : int
        Nombre maximum de serveurs à tester
    """
    print("\n" + "="*80)
    print("COMPARAISON DE DIFFÉRENTES CONFIGURATIONS")
    print("="*80)
    
    print(f"\n{'Médecins':<12} {'Utilisation':<15} {'Attente (min)':<15} {'L (file)':<12} {'Statut':<20}")
    print("-"*80)
    
    for c in range(c_min, c_max + 1):
        resultats = calculer_MMc(lambda_arr, mu_serv, c)
        
        if not resultats['stable']:
            print(f"{c:<12} {'N/A':<15} {'N/A':<15} {'N/A':<12} {'❌ Instable':<20}")
        else:
            util = f"{resultats['taux_utilisation']:.1f}%"
            attente = f"{resultats['Wq_minutes']:.2f}"
            file = f"{resultats['Lq']:.2f}"
            
            # Déterminer le statut
            if resultats['taux_utilisation'] > 90:
                statut = "⚠️ Surchargé"
            elif resultats['taux_utilisation'] < 50:
                statut = "⚠️ Sous-utilisé"
            elif resultats['Wq_minutes'] < 5:
                statut = "✅ Excellent"
            else:
                statut = "✅ Optimal"
            
            print(f"{c:<12} {util:<15} {attente:<15} {file:<12} {statut:<20}")
    
    print("="*80)


def main():
    """
    Fonction principale
    """
    print("\n🏥 MODÈLE DE FILES D'ATTENTE M/M/c")
    print("   Application : Service de consultation hospitalier\n")
    
    # DONNÉES DU PROBLÈME
    print("Contexte : Centre de santé urbain - Service de consultation générale")
    print("Heures d'ouverture : 8h00 - 18h00 (10 heures)\n")
    
    # Paramètres du système
    lambda_arr = 24  # patients par heure
    mu_serv = 10     # patients par heure par médecin
    
    print(f"📊 Observations collectées :")
    print(f"   • Arrivées moyennes : {lambda_arr} patients/heure")
    print(f"   • Capacité par médecin : {mu_serv} patients/heure")
    
    print("\n" + "="*80)
    print("ANALYSE DE DIFFÉRENTES CONFIGURATIONS")
    print("="*80)
    
    # Test avec 2 médecins (insuffisant)
    print("\n📍 SCÉNARIO 1 : 2 médecins")
    resultats_2 = calculer_MMc(lambda_arr, mu_serv, 2)
    afficher_resultats(resultats_2, lambda_arr, mu_serv, 2)
    
    # Test avec 3 médecins (optimal)
    print("\n📍 SCÉNARIO 2 : 3 médecins")
    resultats_3 = calculer_MMc(lambda_arr, mu_serv, 3)
    afficher_resultats(resultats_3, lambda_arr, mu_serv, 3)
    
    # Test avec 4 médecins (sur-dimensionné)
    print("\n📍 SCÉNARIO 3 : 4 médecins")
    resultats_4 = calculer_MMc(lambda_arr, mu_serv, 4)
    afficher_resultats(resultats_4, lambda_arr, mu_serv, 4)
    
    # Comparaison globale
    comparer_configurations(lambda_arr, mu_serv, 2, 5)
    
    # Recommandation finale
    print("\n" + "="*80)
    print("💡 RECOMMANDATION FINALE")
    print("="*80)
    
    print(f"""
    Pour un flux de {lambda_arr} patients/heure :
    
    ✅ CONFIGURATION RECOMMANDÉE : 3 médecins
    
    Avantages :
    • Système stable avec ρ = {resultats_3['rho']:.1%}
    • Temps d'attente acceptable : {resultats_3['Wq_minutes']:.1f} minutes
    • Bonne utilisation des ressources : {resultats_3['taux_utilisation']:.1f}%
    • File d'attente courte : {resultats_3['Lq']:.1f} patients en moyenne
    
    Avec 2 médecins : Système instable (file infinie)
    Avec 4 médecins : Gain marginal faible mais coût supplémentaire important
    
    💰 Analyse coût-bénéfice :
    • 3 médecins = Équilibre optimal qualité/coût
    • Attente réduite sans sur-dimensionnement
    • Taux d'utilisation dans la zone optimale (70-85%)
    """)
    
    print("="*80 + "\n")


if __name__ == "__main__":
    main()