from database.db import get_connection


def ajouter_eleve(nom, prenom, date_naissance=None, id_classe=None, id_annee=None):
    """Inscrit un nouvel élève dans la base de données."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO eleve (nom, prenom, date_naissance, id_classe, id_annee)
        VALUES (?, ?, ?, ?, ?)
    """, (nom, prenom, date_naissance, id_classe, id_annee))
    conn.commit()
    nouvel_id = cursor.lastrowid
    conn.close()
    return nouvel_id


def lire_eleve(id):
    """Retourne les informations d'un élève par son ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.*, c.nom as classe, a.libelle as annee
        FROM eleve e
        LEFT JOIN classe c ON e.id_classe = c.id
        LEFT JOIN annee_scolaire a ON e.id_annee = a.id
        WHERE e.id = ?
    """, (id,))
    eleve = cursor.fetchone()
    conn.close()
    return dict(eleve) if eleve else None


def lister_eleves():
    """Retourne la liste de tous les élèves."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.*, c.nom as classe, a.libelle as annee
        FROM eleve e
        LEFT JOIN classe c ON e.id_classe = c.id
        LEFT JOIN annee_scolaire a ON e.id_annee = a.id
        ORDER BY e.nom, e.prenom
    """)
    eleves = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return eleves


def lister_eleves_par_classe(id_classe):
    """Retourne tous les élèves d'une classe donnée."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM eleve WHERE id_classe = ?
        ORDER BY nom, prenom
    """, (id_classe,))
    eleves = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return eleves


def modifier_eleve(id, nom=None, prenom=None, date_naissance=None,
                   id_classe=None, id_annee=None):
    """Modifie les informations d'un élève existant."""
    eleve = lire_eleve(id)
    if not eleve:
        return False

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE eleve
        SET nom = ?, prenom = ?, date_naissance = ?, id_classe = ?, id_annee = ?
        WHERE id = ?
    """, (
        nom            if nom            is not None else eleve["nom"],
        prenom         if prenom         is not None else eleve["prenom"],
        date_naissance if date_naissance is not None else eleve["date_naissance"],
        id_classe      if id_classe      is not None else eleve["id_classe"],
        id_annee       if id_annee       is not None else eleve["id_annee"],
        id
    ))
    conn.commit()
    conn.close()
    return True


def supprimer_eleve(id):
    """Supprime un élève et toutes ses évaluations associées."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM evaluation WHERE id_eleve = ?", (id,))
    cursor.execute("DELETE FROM utilisateur WHERE id_eleve = ?", (id,))
    cursor.execute("DELETE FROM eleve WHERE id = ?", (id,))
    conn.commit()
    conn.close()
