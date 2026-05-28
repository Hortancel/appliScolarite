class Classe:
    """Représente une classe du lycée (ex: Seconde A, Terminale C)."""

    def __init__(self, nom, id_annee, id=None):
        self.id = id
        self.nom = nom
        self.id_annee = id_annee

    def __repr__(self):
        return f"Classe(id={self.id}, {self.nom})"
