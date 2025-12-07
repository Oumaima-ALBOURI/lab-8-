"""utils.py – Fonctions utilitaires pour la gestion des notes et du calcul de prix.
Cette chaîne entre triples guillemets est lue par help(utils) ou les IDE.
"""
import utils
from utils import moyenne, prix_ttc

import utils
help(utils)

# Constante globale
TAUX_TVA = 0.2  # 20 %

def moyenne(notes):
    """Renvoie la moyenne d'une liste de notes (0 si liste vide)."""
    if not notes:
        return 0
    return sum(notes) / len(notes)


def est_admis(note, seuil=10):
    """Retourne True si la note est ≥ au seuil (par défaut 10)."""
    return note >= seuil


def prix_ttc(prix_ht, taux=TAUX_TVA):
    """Applique un taux de TVA (20 % par défaut) pour obtenir un prix TTC."""
    return prix_ht * (1 + taux)


def formater_rapport(notes):
    """Construit une petite chaîne de rapport à partir d'une liste de notes."""
    moyenne_classe = moyenne(notes)
    notes_valides = [note for note in notes if est_admis(note)]
    lignes = [
        "=== Rapport des notes ===",
        f"Notes : {notes}",
        f"Moyenne : {moyenne_classe:.2f}",
        f"Nombre d'étudiants admis : {len(notes_valides)}",
    ]
    return "\n".join(lignes)
import utils                       # importe tout le module
from utils import moyenne, est_admis  # importe des fonctions ciblées

# Données de test
notes = [12, 9, 15, 8, 17, 13, 19, 10]
prix = 100

# Utilisation via import complet
rapport = utils.formater_rapport(notes)
print(rapport)

# Utilisation via import ciblé
m = moyenne(notes)
print(f"Moyenne calculée (from import) : {m:.2f}")

# Constante globale
prix_ttc = utils.prix_ttc(prix)
print(f"Prix TTC pour {prix} € HT (taux {utils.TAUX_TVA*100:.0f}%) : {prix_ttc:.2f} €")

# Exemple de test d'admission
note_test = 11
print(f"Admis ? {est_admis(note_test)}")

# Bloc exécuté seulement si app.py est lancé directement
if __name__ == "__main__":
    print("Exécution depuis app.py")
from utils import moyenne, est_admis
m = moyenne(notes)
print(est_admis(11))
if __name__ == "__main__":
    print("Tests rapides de utils.py")
    print(moyenne([10, 12, 14]))  
    print(est_admis(11))          
