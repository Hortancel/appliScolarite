from controllers import evaluation_controller as evc


def ligne(n=50):
    print("─" * n)


def pause():
    input("\n  Appuyez sur Entrée pour continuer...")


def menu_principal(utilisateur):
    """
    Menu affiché à un élève connecté.
    utilisateur : dict retourné par auth_controller.connexion()
    """
    id_eleve = utilisateur.get("id_eleve")

    if not id_eleve:
        print("  Erreur : ce compte n'est pas lié à un élève.")
        return

    while True:
        print("\n╔══════════════════════════════════╗")
        print("║       ESPACE ÉLÈVE               ║")
        print("╠══════════════════════════════════╣")
        print("║  1. Voir mes notes               ║")
        print("║  2. Voir ma moyenne              ║")
        print("║  3. Voir mon bulletin            ║")
        print("║  0. Déconnexion                  ║")
        print("╚══════════════════════════════════╝")
        choix = input("  Votre choix : ").strip()

        if choix == "1":
            sem = input("\n  Semestre (1/2, laisser vide pour tout) : ").strip()
            notes = evc.lister_notes_eleve(id_eleve, int(sem) if sem else None)

            if not notes:
                print("  Aucune note enregistrée.")
            else:
                ligne()
                print(f"  {'Semestre':<5} {'Matière':<25} {'Note':>6}")
                ligne()
                for n in notes:
                    print(f"  S{n['semestre']}     {n['matiere']:<25} {n['note']:>6.2f}/20")
                ligne()
            pause()

        elif choix == "2":
            sem = input("\n  Semestre (1/2, vide = global) : ").strip()
            moy = evc.calculer_moyenne(id_eleve, int(sem) if sem else None)
            mention = evc.attribuer_mention(moy)
            print(f"\n  Moyenne : {moy:.2f}/20  —  {mention}")
            pause()

        elif choix == "3":
            sem = input("\n  Semestre (1 ou 2) : ").strip()
            if sem in ("1", "2"):
                evc.afficher_bulletin(id_eleve, int(sem))
            else:
                print("  Semestre invalide.")
            pause()

        elif choix == "0":
            print("\n  À bientôt !\n")
            break

        else:
            print("  Choix invalide.")
