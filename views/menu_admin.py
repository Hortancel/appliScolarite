from controllers import (
    eleve_controller as ec,
    classe_controller as cc,
    matiere_controller as mc,
    evaluation_controller as evc,
    auth_controller as ac,
)


def ligne(char="─", n=50):
    print(char * n)


def pause():
    input("\n  Appuyez sur Entrée pour continuer...")


# ══════════════════════════════════════════════
# MENUS ÉLÈVES
# ══════════════════════════════════════════════

def menu_eleves():
    while True:
        print("\n╔══════════════════════════════╗")
        print("║       GESTION DES ÉLÈVES     ║")
        print("╠══════════════════════════════╣")
        print("║  1. Ajouter un élève         ║")
        print("║  2. Afficher un élève        ║")
        print("║  3. Modifier un élève        ║")
        print("║  4. Supprimer un élève       ║")
        print("║  5. Liste de tous les élèves ║")
        print("║  6. Élèves par classe        ║")
        print("║  0. Retour                   ║")
        print("╚══════════════════════════════╝")
        choix = input("  Votre choix : ").strip()

        if choix == "1":
            print("\n  — Ajouter un élève —")
            nom    = input("  Nom       : ").strip()
            prenom = input("  Prénom    : ").strip()
            dn     = input("  Date de naissance (YYYY-MM-DD, optionnel) : ").strip() or None
            print("\n  Classes disponibles :")
            for cl in cc.lister_classes():
                print(f"    [{cl['id']}] {cl['nom']} ({cl['annee']})")
            id_c = input("  ID classe : ").strip()
            id_a = input("  ID année  : ").strip()
            eid = ec.ajouter_eleve(nom, prenom, dn,
                                   int(id_c) if id_c else None,
                                   int(id_a) if id_a else None)
            print(f"\n  ✓ Élève ajouté avec l'ID {eid}.")
            pause()

        elif choix == "2":
            id_e = input("\n  ID de l'élève : ").strip()
            eleve = ec.lire_eleve(int(id_e))
            if eleve:
                ligne()
                for k, v in eleve.items():
                    print(f"  {k:<20} : {v}")
                ligne()
            else:
                print("  Élève introuvable.")
            pause()

        elif choix == "3":
            id_e  = input("\n  ID de l'élève à modifier : ").strip()
            nom   = input("  Nouveau nom (laisser vide pour ne pas changer) : ").strip() or None
            prenom = input("  Nouveau prénom : ").strip() or None
            ok = ec.modifier_eleve(int(id_e), nom=nom, prenom=prenom)
            print("  ✓ Modifié." if ok else "  ✗ Élève introuvable.")
            pause()

        elif choix == "4":
            id_e = input("\n  ID de l'élève à supprimer : ").strip()
            conf = input("  Confirmer la suppression ? (o/n) : ").strip().lower()
            if conf == "o":
                ec.supprimer_eleve(int(id_e))
                print("  ✓ Élève supprimé.")
            pause()

        elif choix == "5":
            eleves = ec.lister_eleves()
            print(f"\n  {len(eleves)} élève(s) enregistré(s) :")
            ligne()
            for e in eleves:
                print(f"  [{e['id']}] {e['prenom']} {e['nom']} — {e.get('classe', 'Sans classe')}")
            ligne()
            pause()

        elif choix == "6":
            id_c = input("\n  ID de la classe : ").strip()
            eleves = ec.lister_eleves_par_classe(int(id_c))
            print(f"\n  {len(eleves)} élève(s) dans cette classe :")
            ligne()
            for e in eleves:
                print(f"  [{e['id']}] {e['prenom']} {e['nom']}")
            ligne()
            pause()

        elif choix == "0":
            break


# ══════════════════════════════════════════════
# MENUS CLASSES & MATIÈRES
# ══════════════════════════════════════════════

def menu_classes():
    while True:
        print("\n╔══════════════════════════════════╗")
        print("║   GESTION DES CLASSES & MATIÈRES ║")
        print("╠══════════════════════════════════╣")
        print("║  1. Ajouter une année scolaire   ║")
        print("║  2. Ajouter une classe           ║")
        print("║  3. Liste des classes            ║")
        print("║  4. Ajouter une matière          ║")
        print("║  5. Liste des matières           ║")
        print("║  6. Ajouter un enseignant        ║")
        print("║  7. Liste des enseignants        ║")
        print("║  8. Assigner matière à une classe║")
        print("║  9. Matières d'une classe        ║")
        print("║  0. Retour                       ║")
        print("╚══════════════════════════════════╝")
        choix = input("  Votre choix : ").strip()

        if choix == "1":
            lib = input("\n  Libellé de l'année (ex: 2025-2026) : ").strip()
            id_a = cc.ajouter_annee(lib)
            print(f"  ✓ Année ajoutée avec l'ID {id_a}.")
            pause()

        elif choix == "2":
            print("\n  Années disponibles :")
            for a in cc.lister_annees():
                print(f"    [{a['id']}] {a['libelle']}")
            nom  = input("  Nom de la classe : ").strip()
            id_a = input("  ID année         : ").strip()
            id_c = cc.ajouter_classe(nom, int(id_a))
            print(f"  ✓ Classe ajoutée avec l'ID {id_c}.")
            pause()

        elif choix == "3":
            classes = cc.lister_classes()
            ligne()
            for c in classes:
                print(f"  [{c['id']}] {c['nom']} — {c['annee']}")
            ligne()
            pause()

        elif choix == "4":
            nom   = input("\n  Nom de la matière  : ").strip()
            coeff = input("  Coefficient (défaut 1.0) : ").strip()
            coeff = float(coeff) if coeff else 1.0
            id_m  = mc.ajouter_matiere(nom, coeff)
            print(f"  ✓ Matière ajoutée avec l'ID {id_m}.")
            pause()

        elif choix == "5":
            matieres = mc.lister_matieres()
            ligne()
            for m in matieres:
                print(f"  [{m['id']}] {m['nom']} — coeff {m['coefficient']}")
            ligne()
            pause()

        elif choix == "6":
            nom    = input("\n  Nom de l'enseignant  : ").strip()
            prenom = input("  Prénom               : ").strip()
            email  = input("  Email (optionnel)    : ").strip() or None
            id_e   = mc.ajouter_enseignant(nom, prenom, email)
            print(f"  ✓ Enseignant ajouté avec l'ID {id_e}.")
            pause()

        elif choix == "7":
            enseignants = mc.lister_enseignants()
            ligne()
            for e in enseignants:
                print(f"  [{e['id']}] {e['prenom']} {e['nom']} — {e.get('email', '')}")
            ligne()
            pause()

        elif choix == "8":
            id_c = input("\n  ID de la classe   : ").strip()
            id_m = input("  ID de la matière  : ").strip()
            id_e = input("  ID de l'enseignant (optionnel) : ").strip() or None
            cc.assigner_matiere_classe(int(id_c), int(id_m),
                                       int(id_e) if id_e else None)
            print("  ✓ Matière assignée à la classe.")
            pause()

        elif choix == "9":
            id_c = input("\n  ID de la classe : ").strip()
            matieres = cc.lister_matieres_classe(int(id_c))
            ligne()
            for m in matieres:
                ens = f"{m.get('prenom_enseignant', '')} {m.get('nom_enseignant', '')}".strip()
                print(f"  {m['nom']:<25} coeff {m['coefficient']}  — {ens or 'Aucun enseignant'}")
            ligne()
            pause()

        elif choix == "0":
            break


# ══════════════════════════════════════════════
# MENUS NOTES & BULLETINS
# ══════════════════════════════════════════════

def menu_notes():
    while True:
        print("\n╔══════════════════════════════════╗")
        print("║     NOTES & BULLETINS            ║")
        print("╠══════════════════════════════════╣")
        print("║  1. Saisir une note              ║")
        print("║  2. Notes d'un élève             ║")
        print("║  3. Moyenne d'un élève           ║")
        print("║  4. Afficher le bulletin         ║")
        print("║  5. Modifier une note            ║")
        print("║  6. Supprimer une note           ║")
        print("║  0. Retour                       ║")
        print("╚══════════════════════════════════╝")
        choix = input("  Votre choix : ").strip()

        if choix == "1":
            id_e  = input("\n  ID de l'élève   : ").strip()
            id_m  = input("  ID de la matière : ").strip()
            note  = input("  Note (/20)       : ").strip()
            sem   = input("  Semestre (1 ou 2) : ").strip()
            date  = input("  Date (YYYY-MM-DD, optionnel) : ").strip() or None
            evc.ajouter_note(int(id_e), int(id_m), float(note), int(sem), date)
            print("  ✓ Note enregistrée.")
            pause()

        elif choix == "2":
            id_e = input("\n  ID de l'élève : ").strip()
            sem  = input("  Semestre (1/2, laisser vide pour tout) : ").strip()
            notes = evc.lister_notes_eleve(int(id_e), int(sem) if sem else None)
            ligne()
            for n in notes:
                print(f"  S{n['semestre']} | {n['matiere']:<25} {n['note']:.2f}/20")
            ligne()
            pause()

        elif choix == "3":
            id_e = input("\n  ID de l'élève : ").strip()
            sem  = input("  Semestre (1/2, vide = global) : ").strip()
            moy  = evc.calculer_moyenne(int(id_e), int(sem) if sem else None)
            print(f"\n  Moyenne : {moy:.2f}/20  —  {evc.attribuer_mention(moy)}")
            pause()

        elif choix == "4":
            id_e = input("\n  ID de l'élève  : ").strip()
            sem  = input("  Semestre (1 ou 2) : ").strip()
            evc.afficher_bulletin(int(id_e), int(sem))
            pause()

        elif choix == "5":
            id_n = input("\n  ID de la note à modifier : ").strip()
            note = input("  Nouvelle valeur (/20) : ").strip()
            ok   = evc.modifier_note(int(id_n), note=float(note))
            print("  ✓ Note modifiée." if ok else "  ✗ Note introuvable.")
            pause()

        elif choix == "6":
            id_n = input("\n  ID de la note à supprimer : ").strip()
            conf = input("  Confirmer ? (o/n) : ").strip().lower()
            if conf == "o":
                evc.supprimer_note(int(id_n))
                print("  ✓ Note supprimée.")
            pause()

        elif choix == "0":
            break


# ══════════════════════════════════════════════
# MENU COMPTES
# ══════════════════════════════════════════════

def menu_comptes():
    while True:
        print("\n╔══════════════════════════════════╗")
        print("║     GESTION DES COMPTES          ║")
        print("╠══════════════════════════════════╣")
        print("║  1. Créer un compte              ║")
        print("║  2. Liste des comptes            ║")
        print("║  3. Supprimer un compte          ║")
        print("║  0. Retour                       ║")
        print("╚══════════════════════════════════╝")
        choix = input("  Votre choix : ").strip()

        if choix == "1":
            login = input("\n  Login    : ").strip()
            mdp   = input("  Mot de passe : ").strip()
            role  = input("  Rôle (admin/eleve) : ").strip()
            id_e  = None
            if role == "eleve":
                id_e = int(input("  ID de l'élève lié : ").strip())
            ac.creer_compte(login, mdp, role, id_e)
            print("  ✓ Compte créé.")
            pause()

        elif choix == "2":
            comptes = ac.lister_comptes()
            ligne()
            for c in comptes:
                print(f"  [{c['id']}] {c['login']:<20} — {c['role']}")
            ligne()
            pause()

        elif choix == "3":
            login = input("\n  Login du compte à supprimer : ").strip()
            conf  = input("  Confirmer ? (o/n) : ").strip().lower()
            if conf == "o":
                ac.supprimer_compte(login)
                print("  ✓ Compte supprimé.")
            pause()

        elif choix == "0":
            break


# ══════════════════════════════════════════════
# MENU PRINCIPAL ADMIN
# ══════════════════════════════════════════════

def menu_principal():
    while True:
        print("\n╔══════════════════════════════════╗")
        print("║     PANNEAU ADMINISTRATEUR       ║")
        print("╠══════════════════════════════════╣")
        print("║  1. Gestion des élèves           ║")
        print("║  2. Gestion des classes/matières ║")
        print("║  3. Notes & Bulletins            ║")
        print("║  4. Gestion des comptes          ║")
        print("║  0. Déconnexion                  ║")
        print("╚══════════════════════════════════╝")
        choix = input("  Votre choix : ").strip()

        if   choix == "1": menu_eleves()
        elif choix == "2": menu_classes()
        elif choix == "3": menu_notes()
        elif choix == "4": menu_comptes()
        elif choix == "0":
            print("\n  À bientôt !\n")
            break
        else:
            print("  Choix invalide.")
