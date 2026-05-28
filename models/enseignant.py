class Enseignant:
    """Représente un enseignant du lycée."""

    def __init__(self, nom, prenom, email=None, id=None):
        self.id = id
        self.nom = nom
        self.prenom = prenom
        self.email = email

    def __repr__(self):
        return f"Enseignant(id={self.id}, {self.prenom} {self.nom})"
