# Gestion de Scolarité — Lycée

Application de gestion de scolarité en ligne de commande (CLI), développée en Python avec une base de données SQLite.

---

## Fonctionnalités

- Gestion des élèves (inscription, modification, suppression)
- Gestion des classes, matières et enseignants
- Saisie et calcul des notes par semestre
- Calcul automatique des moyennes pondérées et attribution des mentions
- Génération et affichage des bulletins de notes
- Authentification admin / élève avec mots de passe hashés (SHA-256)

---

## Structure du projet

```
gestion_scolarite/
├── main.py                        # Point d'entrée
├── database/
│   └── db.py                      # Connexion SQLite + création des tables
├── models/                        # Classes Python (POO)
│   ├── eleve.py
│   ├── classe.py
│   ├── matiere.py
│   ├── enseignant.py
│   ├── evaluation.py
│   └── utilisateur.py
├── controllers/                   # Logique métier
│   ├── eleve_controller.py
│   ├── classe_controller.py
│   ├── matiere_controller.py
│   ├── evaluation_controller.py
│   └── auth_controller.py
├── views/                         # Interfaces CLI
│   ├── menu_admin.py
│   └── menu_eleve.py
├── tests/                         # Tests pytest
│   ├── test_eleve.py
│   ├── test_evaluation.py
│   ├── test_auth.py
│   └── test_classe.py
├── README.md
└── requirements.txt
```

---

## Installation

```bash
# Cloner le dépôt
git clone <url-du-repo>
cd gestion_scolarite

# Installer les dépendances
pip install -r requirements.txt
```

---

## Lancement

```bash
python main.py
```

La base de données `scolarite.db` sera créée automatiquement dans le dossier `database/` au premier lancement.

---

## Créer le premier compte admin

Avant le premier lancement, exécuter dans un terminal Python :

```python
from database.db import initialiser_base
from controllers.auth_controller import creer_compte

initialiser_base()
creer_compte("admin", "admin123", "admin")
print("Compte admin créé.")
```

---

## Tests

```bash
pytest tests/ -v
```

Objectif : couverture minimale de **80%**.

---

## Exigences techniques

- Python 3.8+
- Architecture POO (6 classes modèles)
- Base de données SQLite (aucune dépendance externe)
- Tests avec pytest

---

## Contributeurs

| Rôle | Module |
|---|---|
| Chef de groupe | Architecture, base de données, intégration |
| Membre 2 | Gestion des élèves |
| Membre 3 | Classes, matières, enseignants |
| Membre 4 | Notes, moyennes, bulletins |
| Membre 5 | Authentification, menus CLI |

---

*Projet TIC2 — Développement Logiciel — FSJP*
