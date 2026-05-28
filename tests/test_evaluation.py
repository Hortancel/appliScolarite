import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.db import reinitialiser_base
from controllers.classe_controller import ajouter_annee, ajouter_classe
from controllers.eleve_controller import ajouter_eleve
from controllers.matiere_controller import ajouter_matiere
from controllers.evaluation_controller import (
    ajouter_note, lire_note, modifier_note, supprimer_note,
    lister_notes_eleve, calculer_moyenne, attribuer_mention,
    generer_bulletin
)


@pytest.fixture(autouse=True)
def reset_db():
    reinitialiser_base()
    yield


@pytest.fixture
def setup():
    id_a  = ajouter_annee("2025-2026")
    id_c  = ajouter_classe("Terminale D", id_a)
    id_e  = ajouter_eleve("Nkolo", "Grace", None, id_c, id_a)
    id_m1 = ajouter_matiere("Mathématiques", 4.0)
    id_m2 = ajouter_matiere("Français", 3.0)
    return {"id_eleve": id_e, "id_m1": id_m1, "id_m2": id_m2}


def test_ajouter_note(setup):
    id_ev = ajouter_note(setup["id_eleve"], setup["id_m1"], 14.5, 1)
    assert id_ev > 0


def test_note_invalide(setup):
    with pytest.raises(ValueError):
        ajouter_note(setup["id_eleve"], setup["id_m1"], 25.0, 1)


def test_semestre_invalide(setup):
    with pytest.raises(ValueError):
        ajouter_note(setup["id_eleve"], setup["id_m1"], 12.0, 3)


def test_lire_note(setup):
    id_ev = ajouter_note(setup["id_eleve"], setup["id_m1"], 16.0, 1)
    note  = lire_note(id_ev)
    assert note is not None
    assert note["note"] == 16.0


def test_modifier_note(setup):
    id_ev = ajouter_note(setup["id_eleve"], setup["id_m1"], 10.0, 1)
    ok    = modifier_note(id_ev, note=13.5)
    assert ok is True
    note = lire_note(id_ev)
    assert note["note"] == 13.5


def test_supprimer_note(setup):
    id_ev = ajouter_note(setup["id_eleve"], setup["id_m1"], 10.0, 1)
    supprimer_note(id_ev)
    assert lire_note(id_ev) is None


def test_calculer_moyenne(setup):
    # Maths coeff 4 : note 16  → 64 pts
    # Français coeff 3 : note 12 → 36 pts
    # Total coeffs 7, total pts 100 → moyenne 100/7 ≈ 14.29
    ajouter_note(setup["id_eleve"], setup["id_m1"], 16.0, 1)
    ajouter_note(setup["id_eleve"], setup["id_m2"], 12.0, 1)
    moy = calculer_moyenne(setup["id_eleve"], semestre=1)
    assert moy == round(100 / 7, 2)


def test_moyenne_sans_notes():
    id_a = ajouter_annee("2024-2025")
    id_c = ajouter_classe("Seconde", id_a)
    id_e = ajouter_eleve("Vide", "Test", None, id_c, id_a)
    assert calculer_moyenne(id_e) == 0.0


def test_attribuer_mention():
    assert attribuer_mention(17.0) == "Très Bien"
    assert attribuer_mention(14.5) == "Bien"
    assert attribuer_mention(12.0) == "Assez Bien"
    assert attribuer_mention(10.0) == "Passable"
    assert attribuer_mention(8.0)  == "Insuffisant"


def test_generer_bulletin(setup):
    ajouter_note(setup["id_eleve"], setup["id_m1"], 15.0, 2)
    ajouter_note(setup["id_eleve"], setup["id_m2"], 13.0, 2)
    bulletin = generer_bulletin(setup["id_eleve"], semestre=2)
    assert bulletin is not None
    assert bulletin["semestre"] == 2
    assert len(bulletin["notes"]) == 2
    assert "moyenne" in bulletin
    assert "mention" in bulletin


def test_generer_bulletin_eleve_inexistant():
    assert generer_bulletin(9999, 1) is None
