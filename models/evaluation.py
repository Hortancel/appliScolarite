class Evaluation:
    """Représente une note attribuée à un élève pour une matière donnée."""

    def __init__(self, id_eleve, id_matiere, note, semestre,
                 date_eval=None, id=None):
        if not (0 <= note <= 20):
            raise ValueError("La note doit être comprise entre 0 et 20.")
        if semestre not in (1, 2):
            raise ValueError("Le semestre doit être 1 ou 2.")

        self.id = id
        self.id_eleve = id_eleve
        self.id_matiere = id_matiere
        self.note = note
        self.semestre = semestre
        self.date_eval = date_eval

    def __repr__(self):
        return (f"Evaluation(eleve={self.id_eleve}, "
                f"matiere={self.id_matiere}, note={self.note}/20)")
