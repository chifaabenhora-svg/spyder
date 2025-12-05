#!/usr/bin/env python3
"""
Programme de vérification de majorité
Demande l'âge de l'utilisateur et vérifie s'il est majeur ou mineur
"""

def verifier_majorite():
    """Demande l'âge et vérifie si la personne est majeure"""
    try:
        age = int(input("Entrez votre âge : "))
        
        if age < 0:
            print("L'âge ne peut pas être négatif.")
            return
        
        if age >= 18:
            print(f"Vous avez {age} ans. Vous êtes majeur(e).")
        else:
            print(f"Vous avez {age} ans. Vous êtes mineur(e).")
            
    except ValueError:
        print("Erreur : Veuillez entrer un nombre valide.")

if __name__ == "__main__":
    verifier_majorite()
