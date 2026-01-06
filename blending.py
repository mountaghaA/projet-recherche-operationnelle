# -*- coding: utf-8 -*-
"""
Script : blending.py
Problème de Blending (Mélange optimal)
Objectif : Déterminer le mélange à coût minimal respectant les contraintes nutritionnelles
"""

from pulp import *

def resoudre_blending(ingredients, contraintes, quantite_totale):
    """
    Résout le problème de mélange optimal
    
    Paramètres:
    -----------
    ingredients : dict
        Dictionnaire des ingrédients avec leurs propriétés
    contraintes : dict
        Contraintes nutritionnelles minimales
    quantite_totale : float
        Quantité totale de mélange à produire
    
    Retour:
    -------
    dict : Solution optimale
    """
    
    # Création du problème d'optimisation (minimisation du coût)
    prob = LpProblem("Probleme_Blending", LpMinimize)
    
    # Variables de décision : quantité de chaque ingrédient
    x = {}
    for nom in ingredients.keys():
        x[nom] = LpVariable(f"x_{nom}", lowBound=0, cat='Continuous')
    
    # Fonction objectif : minimiser le coût total
    prob += lpSum([ingredients[nom]['cout'] * x[nom] for nom in ingredients.keys()]), "Cout_Total"
    
    # Contrainte : quantité totale
    prob += lpSum([x[nom] for nom in ingredients.keys()]) == quantite_totale, "Quantite_Totale"
    
    # Contraintes nutritionnelles
    for nutriment, min_requis in contraintes.items():
        prob += lpSum([ingredients[nom][nutriment] * x[nom] for nom in ingredients.keys()]) >= min_requis, f"Min_{nutriment}"
    
    # Résolution
    prob.solve(PULP_CBC_CMD(msg=0))
    
    # Extraction des résultats
    solution = {}
    cout_total = 0
    
    for nom in ingredients.keys():
        quantite = x[nom].varValue
        if quantite is not None and quantite > 0.001:  # Seuil pour éviter les arrondis négligeables
            solution[nom] = quantite
            cout_total += quantite * ingredients[nom]['cout']
    
    # Calcul des apports nutritionnels réels
    apports = {}
    for nutriment in contraintes.keys():
        apport = sum([ingredients[nom][nutriment] * solution.get(nom, 0) for nom in ingredients.keys()])
        apports[nutriment] = apport
    
    return {
        'solution': solution,
        'cout_total': cout_total,
        'apports': apports,
        'statut': LpStatus[prob.status]
    }


def afficher_solution(resultats, ingredients, contraintes, quantite_totale):
    """
    Affiche les résultats de manière formatée
    
    Paramètres:
    -----------
    resultats : dict
        Résultats de l'optimisation
    ingredients : dict
        Ingrédients disponibles
    contraintes : dict
        Contraintes nutritionnelles
    quantite_totale : float
        Quantité totale à produire
    """
    print("\n" + "="*80)
    print("                    SOLUTION DU PROBLÈME DE BLENDING")
    print("="*80)
    
    print(f"\nStatut de la résolution : {resultats['statut']}")
    
    print("\n" + "="*80)
    print(" COMPOSITION OPTIMALE DU MÉLANGE :")
    print("="*80)
    
    print(f"\n{'Ingrédient':<20} {'Quantité (kg)':<15} {'Proportion (%)':<15} {'Coût (€)':<15}")
    print("-"*80)
    
    for nom, quantite in resultats['solution'].items():
        proportion = (quantite / quantite_totale) * 100
        cout = quantite * ingredients[nom]['cout']
        print(f"{nom:<20} {quantite:<15.2f} {proportion:<15.2f} {cout:<15.2f}")
    
    print("-"*80)
    print(f"{'TOTAL':<20} {quantite_totale:<15.2f} {100:<15.2f} {resultats['cout_total']:<15.2f}")
    print("="*80)
    
    print("\n" + "="*80)
    print("🥗 APPORTS NUTRITIONNELS :")
    print("="*80)
    
    print(f"\n{'Nutriment':<20} {'Requis (min)':<20} {'Obtenu':<20} {'Statut':<20}")
    print("-"*80)
    
    for nutriment, min_requis in contraintes.items():
        obtenu = resultats['apports'][nutriment]
        statut = " OK" if obtenu >= min_requis else "❌ INSUFFISANT"
        print(f"{nutriment.capitalize():<20} {min_requis:<20.2f} {obtenu:<20.2f} {statut:<20}")
    
    print("="*80)
    
    print("\n" + "="*80)
    print(" ANALYSE ÉCONOMIQUE :")
    print("="*80)
    
    print(f"\n   • Quantité produite : {quantite_totale} kg")
    print(f"   • Coût total : {resultats['cout_total']:.2f} €")
    print(f"   • Coût unitaire : {resultats['cout_total']/quantite_totale:.2f} €/kg")
    
    print("\n" + "="*80)
    print(" RÉPARTITION DES COÛTS PAR INGRÉDIENT :")
    print("="*80 + "\n")
    
    for nom, quantite in resultats['solution'].items():
        cout_ingredient = quantite * ingredients[nom]['cout']
        part_cout = (cout_ingredient / resultats['cout_total']) * 100
        print(f"   • {nom} : {cout_ingredient:.2f}€ ({part_cout:.1f}% du coût total)")
    
    print("\n" + "="*80)


def afficher_ingredients(ingredients):
    """
    Affiche les caractéristiques des ingrédients disponibles
    
    Paramètres:
    -----------
    ingredients : dict
        Dictionnaire des ingrédients
    """
    print("\n" + "="*80)
    print("INGRÉDIENTS DISPONIBLES :")
    print("="*80)
    
    # Extraction des nutriments (clés autres que 'cout')
    nutriments = [k for k in list(ingredients.values())[0].keys() if k != 'cout']
    
    # En-tête
    header = f"{'Ingrédient':<15} {'Coût (€/kg)':<15}"
    for nutriment in nutriments:
        header += f"{nutriment.capitalize():<15}"
    print(f"\n{header}")
    print("-"*80)
    
    # Données
    for nom, props in ingredients.items():
        ligne = f"{nom:<15} {props['cout']:<15.2f}"
        for nutriment in nutriments:
            if isinstance(props[nutriment], float):
                ligne += f"{props[nutriment]:<15.2%}"
            else:
                ligne += f"{props[nutriment]:<15}"
        print(ligne)
    
    print("="*80)


def main():
    """
    Fonction principale
    """
    print("\n PROBLÈME DE BLENDING - MÉLANGE OPTIMAL\n")
    print("Contexte : Fabrication d'aliment pour animaux")
    print("Objectif : Minimiser le coût tout en respectant les exigences nutritionnelles\n")
    
    # DONNÉES DU PROBLÈME
    
    # Ingrédients disponibles avec leurs propriétés
    ingredients = {
        "Maïs": {
            "proteines": 0.10,  # 10% de protéines
            "fibres": 0.05,     # 5% de fibres
            "cout": 0.30        # 0,30 €/kg
        },
        "Soja": {
            "proteines": 0.40,  # 40% de protéines
            "fibres": 0.08,     # 8% de fibres
            "cout": 0.60        # 0,60 €/kg
        }
    }
    
    # Quantité totale à produire
    quantite_totale = 100  # kg
    
    # Contraintes nutritionnelles (valeurs minimales absolues pour 100 kg)
    contraintes = {
        "proteines": 20,  # Au moins 20 kg de protéines (20%)
        "fibres": 6       # Au moins 6 kg de fibres (6%)
    }
    
    # Affichage des données
    afficher_ingredients(ingredients)
    
    print(f"\n Quantité à produire : {quantite_totale} kg")
    print(f"\n Contraintes nutritionnelles minimales :")
    for nutriment, valeur in contraintes.items():
        pourcent = (valeur / quantite_totale) * 100
        print(f"   • {nutriment.capitalize()} : {valeur} kg ({pourcent}%)")
    
    # Résolution
    print("\n🔍 Résolution du problème d'optimisation...")
    resultats = resoudre_blending(ingredients, contraintes, quantite_totale)
    
    # Affichage de la solution
    afficher_solution(resultats, ingredients, contraintes, quantite_totale)
    
    # Interprétation
    print("\n" + "="*80)
    print("💡 INTERPRÉTATION :")
    print("="*80)
    
    print(f"""
    Le mélange optimal contient :
    """)
    
    for nom, quantite in resultats['solution'].items():
        proportion = (quantite / quantite_totale) * 100
        print(f"    • {quantite:.2f} kg de {nom} ({proportion:.2f}%)")
    
    print(f"""
    Ce mélange respecte toutes les contraintes nutritionnelles au coût minimal
    de {resultats['cout_total']:.2f}€, soit {resultats['cout_total']/quantite_totale:.2f}€ par kg.
    
    Les contraintes nutritionnelles sont satisfaites avec les marges suivantes :
    """)
    
    for nutriment, min_requis in contraintes.items():
        obtenu = resultats['apports'][nutriment]
        marge = obtenu - min_requis
        pourcent_marge = (marge / min_requis) * 100
        print(f"    • {nutriment.capitalize()} : +{marge:.2f} kg (+{pourcent_marge:.1f}%)")
    
    print("\n" + "="*80 + "\n")


if __name__ == "__main__":
    main()