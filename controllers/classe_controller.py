from database.db import get_connection


# ──────────────────────────────────────────────
# ANNÉES SCOLAIRES
# ──────────────────────────────────────────────

def ajouter_annee(libelle):
    """Crée une nouvelle année scolaire (ex: '2025-2026')."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO annee_scolaire (libelle) VALUES (?)", (libelle,))
    conn.commit()
    id_annee = cursor.lastrowid
    conn.close()
    return id_annee


def lister_annees():
    """Retourne toutes les années scolaires."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM annee_scolaire ORDER BY libelle")
    annees = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return annees


# ──────────────────────────────────────────────
# CLASSES
# ──────────────────────────────────────────────

def ajouter_classe(nom, id_annee):
    """Crée une nouvelle classe pour une année scolaire donnée."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO classe (nom, id_annee) VALUES (?, ?)",
        (nom, id_annee)
    )
    conn.commit()
    id_classe = cursor.lastrowid
    conn.close()
    return id_classe


def lire_classe(id):
    """Retourne les informations d'une classe par son ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.*, a.libelle as annee
        FROM classe c
        JOIN annee_scolaire a ON c.id_annee = a.id
        WHERE c.id = ?
    """, (id,))
    classe = cursor.fetchone()
    conn.close()
    return dict(classe) if classe else None


def lister_classes():
    """Retourne toutes les classes avec leur année scolaire."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.*, a.libelle as annee
        FROM classe c
        JOIN annee_scolaire a ON c.id_annee = a.id
        ORDER BY a.libelle, c.nom
    """)
    classes = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return classes


def modifier_classe(id, nom=None, id_annee=None):
    """Modifie le nom ou l'année d'une classe."""
    classe = lire_classe(id)
    if not classe:
        return False
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE classe SET nom = ?, id_annee = ? WHERE id = ?
    """, (
        nom      if nom      is not None else classe["nom"],
        id_annee if id_annee is not None else classe["id_annee"],
        id
    ))
    conn.commit()
    conn.close()
    return True


def supprimer_classe(id):
    """Supprime une classe et ses associations avec les matières."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM classe_matiere WHERE id_classe = ?", (id,))
    cursor.execute("DELETE FROM classe WHERE id = ?", (id,))
    conn.commit()
    conn.close()


# ──────────────────────────────────────────────
# ASSOCIATION CLASSE ↔ MATIÈRE ↔ ENSEIGNANT
# ──────────────────────────────────────────────

def assigner_matiere_classe(id_classe, id_matiere, id_enseignant=None):
    """Associe une matière à une classe, avec un enseignant optionnel."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT OR REPLACE INTO classe_matiere (id_classe, id_matiere, id_enseignant)
        VALUES (?, ?, ?)
    """, (id_classe, id_matiere, id_enseignant))
    conn.commit()
    conn.close()


def retirer_matiere_classe(id_classe, id_matiere):
    """Retire une matière d'une classe."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        DELETE FROM classe_matiere WHERE id_classe = ? AND id_matiere = ?
    """, (id_classe, id_matiere))
    conn.commit()
    conn.close()


def lister_matieres_classe(id_classe):
    """Retourne toutes les matières d'une classe avec leur enseignant."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT m.id, m.nom, m.coefficient,
               e.nom    as nom_enseignant,
               e.prenom as prenom_enseignant
        FROM classe_matiere cm
        JOIN matiere m ON cm.id_matiere = m.id
        LEFT JOIN enseignant e ON cm.id_enseignant = e.id
        WHERE cm.id_classe = ?
        ORDER BY m.nom
    """, (id_classe,))
    matieres = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return matieres
