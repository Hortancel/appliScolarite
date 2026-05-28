import sys
import os

# Permet d'importer les modules depuis la racine du projet
sys.path.insert(0, os.path.dirname(__file__))

from database.db import initialiser_base
from controllers.auth_controller import connexion
from views import menu_admin, menu_eleve


def ecran_connexion():
    """Affiche l'écran de connexion et retourne l'utilisateur authentifié."""
    print("\n" + "═" * 50)
    print("     SYSTÈME DE GESTION DE SCOLARITÉ")
    print("              Lycée — v1.0")
    print("═" * 50)

    tentatives = 0
    while tentatives < 3:
        login = input("\n  Login       : ").strip()
        mdp   = input("  Mot de passe : ").strip()

        utilisateur = connexion(login, mdp)
        if utilisateur:
            print(f"\n  ✓ Bienvenue, {utilisateur['login']} ({utilisateur['role']}) !")
            return utilisateur

        tentatives += 1
        restantes = 3 - tentatives
        print(f"  ✗ Identifiants incorrects. {restantes} tentative(s) restante(s).")

    print("\n  Trop de tentatives. Fermeture du programme.\n")
    return None


def main():
    # Initialisation de la base de données au premier lancement
    initialiser_base()

    utilisateur = ecran_connexion()
    if not utilisateur:
        sys.exit(1)

    # Redirection vers le bon menu selon le rôle
    if utilisateur["role"] == "admin":
        menu_admin.menu_principal()
    elif utilisateur["role"] == "eleve":
        menu_eleve.menu_principal(utilisateur)
    else:
        print("  Rôle inconnu. Fermeture.")
        sys.exit(1)


if __name__ == "__main__":
    main()
