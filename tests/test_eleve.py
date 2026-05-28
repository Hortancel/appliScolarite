import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.db import initialiser_base, reinitialiser_base
from controllers.eleve_controller import (
    ajouter_eleve, lire_eleve, modifier_eleve,
    supprimer_eleve, lister_eleves, lister_eleves_par_classe
)
from controllers.classe_controller import ajouter_annee, ajouter_classe


@pytest.fixture(autouse=True)
def reset_db():
    """Réinitialise la base avant chaque test."""
    reinitialiser_base()
    yield


@pytest.fixture
def annee_et_classe():
    id_a = ajouter_annee("2025-2026")
    id_c = ajouter_classe("Terminale C", id_a)
    return id_a, id_c


def test_ajouter_eleve(annee_et_classe):
    id_a, id_c = annee_et_classe
    id_e = ajouter_eleve("Kamga", "Junior", "2005-03-15", id_c, id_a)
    assert isinstance(id_e, int)
    assert id_e > 0


def test_lire_eleve(annee_et_classe):
    id_a, id_c = annee_et_classe
    id_e = ajouter_eleve("Kamga", "Junior", None, id_c, id_a)
    eleve = lire_eleve(id_e)
    assert eleve is not None
    assert eleve["nom"] == "Kamga"
    assert eleve["prenom"] == "Junior"


def test_lire_eleve_inexistant():
    assert lire_eleve(9999) is None


def test_modifier_eleve(annee_et_classe):
    id_a, id_c = annee_et_classe
    id_e = ajouter_eleve("Bello", "Marie", None, id_c, id_a)
    ok = modifier_eleve(id_e, nom="Bello-Nkoa")
    assert ok is True
    eleve = lire_eleve(id_e)
    assert eleve["nom"] == "Bello-Nkoa"


def test_supprimer_eleve(annee_et_classe):
    id_a, id_c = annee_et_classe
    id_e = ajouter_eleve("Fouda", "Paul", None, id_c, id_a)
    supprimer_eleve(id_e)
    assert lire_eleve(id_e) is None


def test_lister_eleves(annee_et_classe):
    id_a, id_c = annee_et_classe
    ajouter_eleve("Alpha", "A", None, id_c, id_a)
    ajouter_eleve("Beta", "B", None, id_c, id_a)
    eleves = lister_eleves()
    assert len(eleves) == 2


def test_lister_eleves_par_classe(annee_et_classe):
    id_a, id_c = annee_et_classe
    id_a2 = ajouter_annee("2024-2025")
    id_c2 = ajouter_classe("Seconde A", id_a2)
    ajouter_eleve("X", "X", None, id_c, id_a)
    ajouter_eleve("Y", "Y", None, id_c2, id_a2)
    eleves_c = lister_eleves_par_classe(id_c)
    assert len(eleves_c) == 1
    assert eleves_c[0]["nom"] == "X"
