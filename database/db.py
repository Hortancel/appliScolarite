import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "scolarite.db")


def get_connection():
    """Retourne une connexion à la base de données SQLite."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Accès aux colonnes par nom
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def initialiser_base():
    """Crée toutes les tables si elles n'existent pas encore."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS annee_scolaire (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            libelle TEXT NOT NULL UNIQUE
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS classe (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            nom      TEXT NOT NULL,
            id_annee INTEGER NOT NULL,
            FOREIGN KEY (id_annee) REFERENCES annee_scolaire(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS enseignant (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            nom    TEXT NOT NULL,
            prenom TEXT NOT NULL,
            email  TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS matiere (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            nom         TEXT NOT NULL,
            coefficient REAL NOT NULL DEFAULT 1.0
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS classe_matiere (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            id_classe     INTEGER NOT NULL,
            id_matiere    INTEGER NOT NULL,
            id_enseignant INTEGER,
            FOREIGN KEY (id_classe)     REFERENCES classe(id),
            FOREIGN KEY (id_matiere)    REFERENCES matiere(id),
            FOREIGN KEY (id_enseignant) REFERENCES enseignant(id),
            UNIQUE (id_classe, id_matiere)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS eleve (
            id             INTEGER PRIMARY KEY AUTOINCREMENT,
            nom            TEXT NOT NULL,
            prenom         TEXT NOT NULL,
            date_naissance TEXT,
            id_classe      INTEGER,
            id_annee       INTEGER,
            FOREIGN KEY (id_classe) REFERENCES classe(id),
            FOREIGN KEY (id_annee)  REFERENCES annee_scolaire(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS evaluation (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            id_eleve   INTEGER NOT NULL,
            id_matiere INTEGER NOT NULL,
            note       REAL NOT NULL CHECK(note >= 0 AND note <= 20),
            semestre   INTEGER NOT NULL CHECK(semestre IN (1, 2)),
            date_eval  TEXT,
            FOREIGN KEY (id_eleve)   REFERENCES eleve(id),
            FOREIGN KEY (id_matiere) REFERENCES matiere(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS utilisateur (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            login       TEXT NOT NULL UNIQUE,
            mot_de_passe TEXT NOT NULL,
            role        TEXT NOT NULL CHECK(role IN ('admin', 'eleve')),
            id_eleve    INTEGER,
            FOREIGN KEY (id_eleve) REFERENCES eleve(id)
        )
    """)

    conn.commit()
    conn.close()


def reinitialiser_base():
    """Supprime et recrée toutes les tables. Utiliser avec précaution."""
    conn = get_connection()
    cursor = conn.cursor()
    for table in ["utilisateur", "evaluation", "eleve", "classe_matiere",
                  "matiere", "enseignant", "classe", "annee_scolaire"]:
        cursor.execute(f"DROP TABLE IF EXISTS {table}")
    conn.commit()
    conn.close()
    initialiser_base()


if __name__ == "__main__":
    initialiser_base()
    print("Base de données initialisée avec succès.")
