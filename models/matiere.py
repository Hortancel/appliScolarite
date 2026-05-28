class Matiere:
    """Représente une matière enseignée au lycée."""

    def __init__(self, nom, coefficient=1.0, id=None):
        self.id = id
        self.nom = nom
        self.coefficient = coefficient

    def __repr__(self):
        return f"Matiere(id={self.id}, {self.nom}, coeff={self.coefficient})"
