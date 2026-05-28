import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.db import reinitialiser_base
from controllers.classe_controller import (
    ajouter_annee, lister_annees,
    ajouter_classe, lire_classe, modifier_classe,
    supprimer_classe, lister_classes,
    assigner_matiere_classe, lister_matieres_classe
)
from controllers.matiere_controller import ajouter_matiere, ajouter_enseignant


@pytest.fixture(autouse=True)
def reset_db():
    reinitialiser_base()
    yield


def test_ajouter_annee():
    id_a = ajouter_annee("2025-2026")
    assert id_a > 0


def test_lister_annees():
    ajouter_annee("2024-2025")
    ajouter_annee("2025-2026")
    assert len(lister_annees()) == 2


def test_ajouter_classe():
    id_a = ajouter_annee("2025-2026")
    id_c = ajouter_classe("Terminale A", id_a)
    assert id_c > 0


def test_lire_classe():
    id_a = ajouter_annee("2025-2026")
    id_c = ajouter_classe("Seconde B", id_a)
    classe = lire_classe(id_c)
    assert classe["nom"] == "Seconde B"
    assert classe["annee"] == "2025-2026"


def test_modifier_classe():
    id_a = ajouter_annee("2025-2026")
    id_c = ajouter_classe("Seconde B", id_a)
    modifier_classe(id_c, nom="Seconde C")
    assert lire_classe(id_c)["nom"] == "Seconde C"


def test_supprimer_classe():
    id_a = ajouter_annee("2025-2026")
    id_c = ajouter_classe("Terminale D", id_a)
    supprimer_classe(id_c)
    assert lire_classe(id_c) is None


def test_assigner_matiere_classe():
    id_a  = ajouter_annee("2025-2026")
    id_c  = ajouter_classe("Première C", id_a)
    id_m  = ajouter_matiere("Physique", 3.0)
    id_e  = ajouter_enseignant("Mbarga", "Jean")
    assigner_matiere_classe(id_c, id_m, id_e)
    matieres = lister_matieres_classe(id_c)
    assert len(matieres) == 1
    assert matieres[0]["nom"] == "Physique"
