#!/usr/bin/env python3

try:
    age = int(input("Entrez votre âge : "))
    if age >= 18:
        print("Vous êtes majeur(e).")
    else:
        print("Vous êtes mineur(e).")
except ValueError:
    print("Veuillez entrer un âge valide (un nombre entier).")