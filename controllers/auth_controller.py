import hashlib
from database.db import get_connection


def _hasher(mot_de_passe: str) -> str:
    """Hash SHA-256 du mot de passe."""
    return hashlib.sha256(mot_de_passe.encode()).hexdigest()


def creer_compte(login, mot_de_passe, role, id_eleve=None):
    """
    Crée un compte utilisateur.
    role : 'admin' ou 'eleve'
    id_eleve : obligatoire si role == 'eleve'
    """
    if role not in ("admin", "eleve"):
        raise ValueError("Le rôle doit être 'admin' ou 'eleve'.")
    if role == "eleve" and id_eleve is None:
        raise ValueError("Un compte élève doit être lié à un élève existant.")

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO utilisateur (login, mot_de_passe, role, id_eleve)
            VALUES (?, ?, ?, ?)
        """, (login, _hasher(mot_de_passe), role, id_eleve))
        conn.commit()
        return cursor.lastrowid
    except Exception as e:
        raise e
    finally:
        conn.close()


def connexion(login, mot_de_passe):
    """
    Vérifie les identifiants et retourne le compte si valide, sinon None.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM utilisateur WHERE login = ? AND mot_de_passe = ?
    """, (login, _hasher(mot_de_passe)))
    utilisateur = cursor.fetchone()
    conn.close()
    return dict(utilisateur) if utilisateur else None


def modifier_mot_de_passe(login, ancien_mdp, nouveau_mdp):
    """Change le mot de passe après vérification de l'ancien."""
    if not connexion(login, ancien_mdp):
        return False
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE utilisateur SET mot_de_passe = ? WHERE login = ?
    """, (_hasher(nouveau_mdp), login))
    conn.commit()
    conn.close()
    return True


def supprimer_compte(login):
    """Supprime un compte utilisateur."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM utilisateur WHERE login = ?", (login,))
    conn.commit()
    conn.close()


def lister_comptes():
    """Retourne tous les comptes utilisateurs (sans les mots de passe)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, login, role, id_eleve FROM utilisateur")
    comptes = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return comptes
