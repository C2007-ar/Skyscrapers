# Phase 2 : Puzzle 6x6 avec backtracking et forward checking
from itertools import permutations
from Respecte import Respecte
from Forward_Checking import forward_checking
Cas_Possibles_6 = list(permutations((1, 2, 3, 4, 5, 6)))
def solve_puzzle_6x6(clues):
    """Résout un puzzle Gratte-Ciels 6x6 par backtracking avec forward
    checking.

    Le principe général est le même que pour le 4x4 (construction ligne par
    ligne avec retour en arrière), mais chaque ajout de ligne est
    immédiatement validé vis-à-vis des contraintes de colonnes encore
    incomplètes grâce à `forward_checking`. Cela permet d'éliminer des
    branches de recherche beaucoup plus tôt et donc de réduire fortement le
    nombre de tentatives inutiles par rapport à un backtracking naïf.

    Args:
        clues (Sequence[int]): Tuple de 24 indices de visibilité, dans
            l'ordre [haut(6), droite(6), bas(6), gauche(6)].

    Returns:
        list[tuple[int, ...]] | None: La grille solution (liste de 6
            tuples de 6 entiers), ou None si aucune solution n'existe.

    Raises:
        IndexError: Si `clues` ne contient pas exactement 24 valeurs.
    """
    haut = clues[0:6]
    droite = clues[6:12]
    bas = clues[12:18]
    gauche = clues[18:24]
    Candidats_Possibles = []
        # Pré-calcul des lignes compatibles avec les indices de visibilité.
    for r in range(6):
        Clue_gauche = gauche[r]
        Clue_droite = droite[5 - r]
        lignes = []
        for ligne in Cas_Possibles_6:
            if Respecte(ligne, Clue_gauche, Clue_droite):
                lignes.append(ligne)
        Candidats_Possibles.append(lignes)

    def backtrack(Matrice):
        """Construit récursivement la grille ligne par ligne avec forward
        checking.

        Args:
            Matrice (list[tuple[int, ...]]): Grille partiellement
                construite.

        Returns:
            list[tuple[int, ...]] | None: La grille complète (dans l'ordre
                haut vers bas) si une solution existe, None sinon.
        """
        Nombre_Ligne = len(Matrice)
        if Nombre_Ligne == 6:
            return [tuple(l) for l in reversed(Matrice)]

        for Candidat in Candidats_Possibles[Nombre_Ligne]:
            if not forward_checking(Matrice, Candidat, haut, bas):
                continue
            Matrice.append(Candidat)
            result = backtrack(Matrice)
            if result:
                return result
            Matrice.pop()

    return backtrack([])
