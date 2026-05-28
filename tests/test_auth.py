import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.db import reinitialiser_base
from controllers.classe_controller import ajouter_annee, ajouter_classe
from controllers.eleve_controller import ajouter_eleve
from controllers.auth_controller import (
    creer_compte, connexion, modifier_mot_de_passe,
    supprimer_compte, lister_comptes
)


@pytest.fixture(autouse=True)
def reset_db():
    reinitialiser_base()
    yield


@pytest.fixture
def eleve():
    id_a = ajouter_annee("2025-2026")
    id_c = ajouter_classe("Première A", id_a)
    return ajouter_eleve("Test", "Eleve", None, id_c, id_a)


def test_creer_compte_admin():
    id_u = creer_compte("admin1", "secret123", "admin")
    assert id_u > 0


def test_creer_compte_eleve(eleve):
    id_u = creer_compte("eleve1", "pass456", "eleve", eleve)
    assert id_u > 0


def test_role_invalide():
    with pytest.raises(ValueError):
        creer_compte("x", "y", "directeur")


def test_eleve_sans_id_eleve():
    with pytest.raises(ValueError):
        creer_compte("x", "y", "eleve")


def test_connexion_valide():
    creer_compte("admin1", "secret", "admin")
    user = connexion("admin1", "secret")
    assert user is not None
    assert user["role"] == "admin"


def test_connexion_mauvais_mdp():
    creer_compte("admin1", "secret", "admin")
    assert connexion("admin1", "mauvais") is None


def test_connexion_login_inexistant():
    assert connexion("fantome", "xyz") is None


def test_modifier_mot_de_passe():
    creer_compte("admin1", "ancien", "admin")
    ok = modifier_mot_de_passe("admin1", "ancien", "nouveau")
    assert ok is True
    assert connexion("admin1", "nouveau") is not None
    assert connexion("admin1", "ancien") is None


def test_modifier_mdp_ancien_incorrect():
    creer_compte("admin1", "correct", "admin")
    ok = modifier_mot_de_passe("admin1", "incorrect", "nouveau")
    assert ok is False


def test_supprimer_compte():
    creer_compte("admin1", "123", "admin")
    supprimer_compte("admin1")
    assert connexion("admin1", "123") is None


def test_lister_comptes():
    creer_compte("admin1", "a", "admin")
    creer_compte("admin2", "b", "admin")
    comptes = lister_comptes()
    assert len(comptes) == 2
