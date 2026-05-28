class Eleve:
    """Représente un élève inscrit au lycée."""

    def __init__(self, nom, prenom, date_naissance=None,
                 id_classe=None, id_annee=None, id=None):
        self.id = id
        self.nom = nom
        self.prenom = prenom
        self.date_naissance = date_naissance
        self.id_classe = id_classe
        self.id_annee = id_annee

    def __repr__(self):
        return f"Eleve(id={self.id}, {self.prenom} {self.nom})"
