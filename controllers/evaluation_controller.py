from database.db import get_connection


# ──────────────────────────────────────────────
# GESTION DES NOTES
# ──────────────────────────────────────────────

def ajouter_note(id_eleve, id_matiere, note, semestre, date_eval=None):
    """Enregistre une note pour un élève dans une matière."""
    if not (0 <= note <= 20):
        raise ValueError("La note doit être entre 0 et 20.")
    if semestre not in (1, 2):
        raise ValueError("Le semestre doit être 1 ou 2.")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO evaluation (id_eleve, id_matiere, note, semestre, date_eval)
        VALUES (?, ?, ?, ?, ?)
    """, (id_eleve, id_matiere, note, semestre, date_eval))
    conn.commit()
    id_eval = cursor.lastrowid
    conn.close()
    return id_eval


def lire_note(id):
    """Retourne une évaluation par son ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM evaluation WHERE id = ?", (id,))
    note = cursor.fetchone()
    conn.close()
    return dict(note) if note else None


def modifier_note(id, note=None, semestre=None, date_eval=None):
    """Modifie une note existante."""
    evaluation = lire_note(id)
    if not evaluation:
        return False
    if note is not None and not (0 <= note <= 20):
        raise ValueError("La note doit être entre 0 et 20.")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE evaluation SET note = ?, semestre = ?, date_eval = ? WHERE id = ?
    """, (
        note      if note      is not None else evaluation["note"],
        semestre  if semestre  is not None else evaluation["semestre"],
        date_eval if date_eval is not None else evaluation["date_eval"],
        id
    ))
    conn.commit()
    conn.close()
    return True


def supprimer_note(id):
    """Supprime une évaluation."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM evaluation WHERE id = ?", (id,))
    conn.commit()
    conn.close()


def lister_notes_eleve(id_eleve, semestre=None):
    """Retourne toutes les notes d'un élève, avec filtre semestre optionnel."""
    conn = get_connection()
    cursor = conn.cursor()
    if semestre:
        cursor.execute("""
            SELECT ev.*, m.nom as matiere, m.coefficient
            FROM evaluation ev
            JOIN matiere m ON ev.id_matiere = m.id
            WHERE ev.id_eleve = ? AND ev.semestre = ?
            ORDER BY m.nom
        """, (id_eleve, semestre))
    else:
        cursor.execute("""
            SELECT ev.*, m.nom as matiere, m.coefficient
            FROM evaluation ev
            JOIN matiere m ON ev.id_matiere = m.id
            WHERE ev.id_eleve = ?
            ORDER BY ev.semestre, m.nom
        """, (id_eleve,))
    notes = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return notes


# ──────────────────────────────────────────────
# CALCULS
# ──────────────────────────────────────────────

def calculer_moyenne(id_eleve, semestre=None):
    """Calcule la moyenne pondérée d'un élève (par semestre ou globale)."""
    notes = lister_notes_eleve(id_eleve, semestre)
    if not notes:
        return 0.0

    total_points = sum(n["note"] * n["coefficient"] for n in notes)
    total_coeffs  = sum(n["coefficient"] for n in notes)

    if total_coeffs == 0:
        return 0.0
    return round(total_points / total_coeffs, 2)


def attribuer_mention(moyenne):
    """Retourne la mention correspondant à une moyenne."""
    if moyenne >= 16:
        return "Très Bien"
    elif moyenne >= 14:
        return "Bien"
    elif moyenne >= 12:
        return "Assez Bien"
    elif moyenne >= 10:
        return "Passable"
    else:
        return "Insuffisant"


# ──────────────────────────────────────────────
# BULLETIN
# ──────────────────────────────────────────────

def generer_bulletin(id_eleve, semestre):
    """Génère le bulletin complet d'un élève pour un semestre donné."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.*, c.nom as classe, a.libelle as annee
        FROM eleve e
        LEFT JOIN classe c ON e.id_classe = c.id
        LEFT JOIN annee_scolaire a ON e.id_annee = a.id
        WHERE e.id = ?
    """, (id_eleve,))
    eleve = cursor.fetchone()
    conn.close()

    if not eleve:
        return None

    notes   = lister_notes_eleve(id_eleve, semestre)
    moyenne = calculer_moyenne(id_eleve, semestre)
    mention = attribuer_mention(moyenne)

    return {
        "eleve"   : dict(eleve),
        "semestre": semestre,
        "notes"   : notes,
        "moyenne" : moyenne,
        "mention" : mention,
    }


def afficher_bulletin(id_eleve, semestre):
    """Affiche le bulletin formaté dans le terminal."""
    bulletin = generer_bulletin(id_eleve, semestre)
    if not bulletin:
        print("  Élève introuvable.")
        return

    e = bulletin["eleve"]
    ligne = "=" * 56

    print(f"\n{ligne}")
    print(f"       BULLETIN DE NOTES  —  SEMESTRE {bulletin['semestre']}")
    print(ligne)
    print(f"  Élève   : {e['prenom']} {e['nom']}")
    print(f"  Classe  : {e.get('classe', 'N/A')}")
    print(f"  Année   : {e.get('annee', 'N/A')}")
    print(f"  {'-' * 52}")
    print(f"  {'Matière':<28} {'Note':>6}  {'Coeff':>5}")
    print(f"  {'-' * 52}")

    for n in bulletin["notes"]:
        print(f"  {n['matiere']:<28} {n['note']:>6.2f}  {n['coefficient']:>5.1f}")

    print(f"  {'-' * 52}")
    print(f"  Moyenne générale : {bulletin['moyenne']:.2f} / 20")
    print(f"  Mention          : {bulletin['mention']}")
    print(f"{ligne}\n")
