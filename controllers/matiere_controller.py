from database.db import get_connection


# ──────────────────────────────────────────────
# MATIÈRES
# ──────────────────────────────────────────────

def ajouter_matiere(nom, coefficient=1.0):
    """Ajoute une nouvelle matière."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO matiere (nom, coefficient) VALUES (?, ?)",
        (nom, coefficient)
    )
    conn.commit()
    id_matiere = cursor.lastrowid
    conn.close()
    return id_matiere


def lire_matiere(id):
    """Retourne une matière par son ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM matiere WHERE id = ?", (id,))
    matiere = cursor.fetchone()
    conn.close()
    return dict(matiere) if matiere else None


def lister_matieres():
    """Retourne toutes les matières."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM matiere ORDER BY nom")
    matieres = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return matieres


def modifier_matiere(id, nom=None, coefficient=None):
    """Modifie le nom ou le coefficient d'une matière."""
    matiere = lire_matiere(id)
    if not matiere:
        return False
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE matiere SET nom = ?, coefficient = ? WHERE id = ?
    """, (
        nom         if nom         is not None else matiere["nom"],
        coefficient if coefficient is not None else matiere["coefficient"],
        id
    ))
    conn.commit()
    conn.close()
    return True


def supprimer_matiere(id):
    """Supprime une matière."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM classe_matiere WHERE id_matiere = ?", (id,))
    cursor.execute("DELETE FROM matiere WHERE id = ?", (id,))
    conn.commit()
    conn.close()


# ──────────────────────────────────────────────
# ENSEIGNANTS
# ──────────────────────────────────────────────

def ajouter_enseignant(nom, prenom, email=None):
    """Ajoute un nouvel enseignant."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO enseignant (nom, prenom, email) VALUES (?, ?, ?)",
        (nom, prenom, email)
    )
    conn.commit()
    id_enseignant = cursor.lastrowid
    conn.close()
    return id_enseignant


def lire_enseignant(id):
    """Retourne un enseignant par son ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM enseignant WHERE id = ?", (id,))
    ens = cursor.fetchone()
    conn.close()
    return dict(ens) if ens else None


def lister_enseignants():
    """Retourne tous les enseignants."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM enseignant ORDER BY nom, prenom")
    enseignants = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return enseignants


def modifier_enseignant(id, nom=None, prenom=None, email=None):
    """Modifie les informations d'un enseignant."""
    ens = lire_enseignant(id)
    if not ens:
        return False
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE enseignant SET nom = ?, prenom = ?, email = ? WHERE id = ?
    """, (
        nom    if nom    is not None else ens["nom"],
        prenom if prenom is not None else ens["prenom"],
        email  if email  is not None else ens["email"],
        id
    ))
    conn.commit()
    conn.close()
    return True


def supprimer_enseignant(id):
    """Supprime un enseignant."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE classe_matiere SET id_enseignant = NULL WHERE id_enseignant = ?",
        (id,)
    )
    cursor.execute("DELETE FROM enseignant WHERE id = ?", (id,))
    conn.commit()
    conn.close()
