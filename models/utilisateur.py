import hashlib


class Utilisateur:
    """Représente un compte utilisateur (admin ou élève)."""

    ROLES_VALIDES = ("admin", "eleve")

    def __init__(self, login, mot_de_passe, role, id_eleve=None, id=None):
        if role not in self.ROLES_VALIDES:
            raise ValueError(f"Rôle invalide. Choisir parmi : {self.ROLES_VALIDES}")

        self.id = id
        self.login = login
        self.mot_de_passe = mot_de_passe  # Déjà hashé lors du stockage
        self.role = role
        self.id_eleve = id_eleve

    @staticmethod
    def hasher(mot_de_passe: str) -> str:
        """Retourne le hash SHA-256 du mot de passe."""
        return hashlib.sha256(mot_de_passe.encode()).hexdigest()

    def est_admin(self) -> bool:
        return self.role == "admin"

    def __repr__(self):
        return f"Utilisateur(login={self.login}, role={self.role})"
